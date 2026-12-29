# Parallelismen im Alten und Neuen Testament

[Zur Wortsuche und zum Bearbeitungsstand](https://retoweber.info/bible-parallelism/)

Untersucht werden Parallelismen innerhalb von Versen und zwischen benachbarten Versen sowie bei wiederkehrenden Formulierungen über größere Abstände. Eine Zuordnung gilt für die konkrete Stelle. Auch in antithetischen Versen können zwei Wörter dieselbe Rolle spielen, ohne Gegensätze zu sein.

## Neues Testament

[Wortsuche im NT](https://retoweber.info/bible-parallelism/?nt#wort/G5457) · [Bibelstellen](https://retoweber.info/bible-parallelism/?nt#verses) · [Fortschritt](https://retoweber.info/bible-parallelism/?nt#plan)

Alle 27 Bücher sind erfasst. Von den 7.957 Verspositionen der deutschen Datei haben 512 mindestens eine Zuordnung. 509 ausgewählte Analysen enthalten 1.132 Wortpaare und 15 Verbindungen mit Wortgruppen. 641 griechische Strong-Nummern sind auswählbar. Die Auswahl ist vorläufig und fachlich ungeprüft. Sie erfasst vor allem parallele Aussagen, Gegenüberstellungen, Vergleiche und Wiederholungen. Eine vollständige Identifizierung aller Parallelismen steht aus.

* [Licht G5457](https://retoweber.info/bible-parallelism/?nt#wort/G5457) entspricht in 2. Korinther 6,14 der Gerechtigkeit. Der Gegensatz zur Finsternis steht in der zweiten Frage.
* [Geist G4151](https://retoweber.info/bible-parallelism/?nt#wort/G4151) entspricht in Jakobus 2,26 den Werken. Der Körper ohne Geist veranschaulicht dort den Glauben ohne Werke.
* [Liebe G26](https://retoweber.info/bible-parallelism/?nt#wort/G26) und [lieben G25](https://retoweber.info/bible-parallelism/?nt#wort/G25) sind getrennt auswählbar. Auch griechische Grundformen und belegte Wortformen lassen sich mit oder ohne Akzente suchen.

[Analysen als JSON](data/nt/parallelismen.json) · [Paare als CSV](data/nt/parallelismen.csv) · [Versverzeichnis](data/nt/verse.csv) · [Buchstatistik](data/nt/stand.csv) · [Prüfbericht zu 478 Vorschlägen](data/nt/pruefung.csv)

### Quellen und Bearbeitung des NT

Elberfelder 1905 aus GetBible, dieselbe deutsche Datei wie beim AT. Für das Griechische wurde das [Translators Amalgamated Greek New Testament](https://STEPBible.github.io/STEPBible-Data/) von STEPBible.org und Tyndale House, Cambridge, unter [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) verwendet. Die Auswahl beschränkt sich auf Wörter mit der Editionsmarkierung WH (Westcott und Hort). Schreibung und Reihenfolge folgen der zusammengesetzten TAGNT-Datei. Die Auswahl ist keine diplomatische Wiedergabe der Druckausgabe. Der Index nutzt die Spalte sStrong mit G-Präfix ohne führende Nullen. Auch erweiterte Kennungen der Quelle wie G6063 bleiben erhalten.

Für die Analyse wurden Satzzeichen an Wortgrenzen entfernt, Versgrenzen für die deutsche Ausgabe angepasst, Ausschnitte gebildet und deutsche Kurzglossen, Beziehungen und Erklärungen ergänzt. Die ursprünglichen Wortkennungen stehen im JSON. Bei 17 Verspositionen fehlt eine WH-Zuordnung. Die deutsche Vorlage enthält auch Platzhalter. Das Verzeichnis nennt die jeweiligen TAGNT-Referenzen, darunter die abweichenden Grenzen in Lukas 1,46–47 und 3. Johannes 1,14. Unterschiede zwischen den Textfassungen bleiben möglich.

In nt-stellen.txt und nt-auswahl.txt bezeichnen die Zahlen die griechischen Wortpositionen ab 1 nach Anpassung der Versgrenzen. Bei Verspaaren beginnt die Zählung rechts erneut bei 1. Das Zeichen = steht für dieselbe Strong-Nummer, : für Ähnlichkeit, ~ für Entsprechung und ! für Gegensatz. Die Beziehung einzelner Wörter kann von der Beziehung der Aussagen abweichen. Die 478 zusätzlichen automatischen Vorschläge beruhen auf wiederholten Inhaltswörtern nahe einer möglichen deutschen Satzgrenze. Darunter sind auch Erzählungen und Namenslisten. Für jeden Vorschlag ist die Entscheidung in nt-pruefung.csv festgehalten. 299 wurden nach Prüfung von Satzbau, Bedeutung und griechischen Wortpositionen aufgenommen. Für diese Stellen berücksichtigt der Import auch WH-Lesarten im Variantenfeld und WH-Markierungen mit abweichender Wortstellung in TAGNT-Reihenfolge. 179 blieben wegen Aufzählungen und Formeln (liste), Erzählzusammenhang (bericht), Redeaufnahme (rede) oder unsicherer Gliederung im Argument (logik) außerhalb des Registers. Der Prüfbericht enthält die ursprüngliche Teilung, den Entscheidungsgrund und bei Aufnahme (a) die tatsächlich ausgewählten Ausschnitte. Die Prüfung erfolgte durch KI. Die offene Liste data/nt/sichtung.csv ist derzeit leer.

### NT-Daten reproduzieren

Aus dem [verwendeten Stand von STEPBible](https://github.com/STEPBible/STEPBible-Data/tree/5de0a47f35f0fc13dfe1430d104e5db8a4285f9c/Translators%20Amalgamated%20OT%2BNT) die beiden Dateien mit dem Präfix TAGNT als Mat-Jhn.txt und Act-Rev.txt in einem lokalen Ordner tagnt speichern. Das Skript prüft die Dateiprüfsummen. Die Quelldateien werden nicht im Repository mitgeliefert.

    python nt.py elb.json tagnt
    python test_nt.py

## Altes Testament · Alle 39 Bücher

Die [Übersicht](data/stand.csv) zählt 23.145 Verse der Elberfelder 1905. Für 5.872 Verse gibt es mindestens eine Zuordnung. Die 6.048 Analysen umfassen auch Verspaare und mehrere Gliederungen einzelner Verse. Das Verzeichnis ist vollständig, die Auswahl der Parallelismen ist vorläufig und fachlich ungeprüft.

### Prüfung der 311 Vorschläge

Die KI hat die 311 Vorschläge einzeln geprüft und 111 Analysen mit 274 Wortpaaren und drei Verbindungen mit Wortgruppen ergänzt. 200 Vorschläge blieben außerhalb der Auswahl. Der [Prüfbericht](data/pruefung.csv) stellt die ursprünglichen Vorschläge den Entscheidungen gegenüber. Bei Aufnahme enthält er auch die Begründung und die tatsächlich analysierten Glieder. Bei Ablehnung nennt er den jeweiligen Hauptgrund. Die [Buchstatistik](data/stand.csv) zeigt den aktuellen Stand. Die fachliche Prüfung steht aus.

* [Licht und Finsternis](https://retoweber.info/bible-parallelism/#wort/H216) bilden in 1. Mose 1,5 zusammen mit Tag und Nacht zwei Gegensatzpaare. Der ursprüngliche Vorschlag trennte erst nach beiden Benennungen.
* In Nehemia 9,15 entsprechen Brot und Wasser den beiden Bedürfnissen Hunger und Durst. Im Wortregister stehen Brot neben Wasser und Hunger neben Durst.
* In 1. Könige 20,36 spiegelt der Bericht die Ankündigung des Löwenangriffs. Die hebräischen Wörter für Schlagen und Löwe erscheinen in umgekehrter Reihenfolge.

Der automatische Suchlauf in sichtung.py suchte in unbelegten Versen mit eindeutiger MT-Referenz und höchstens 22 Wörtern nach mindestens zwei lexikalischen Verbindungen über einen Einschnitt hinweg. Mindestens eine Verbindung ging über bloße Wiederholung hinaus. at-pruefung.csv speichert die damaligen Treffer mit Entscheidung. Der Code a steht für Aufnahme. liste, bericht, rede und satz bezeichnen Formeln oder Aufzählungen, Erzählfolgen, Redeaufnahme und unsichere Satzgliederung. at-auswahl.txt enthält die neuen Gliederungen und Wortpositionen ab 1 im MT-Vers. Geprüfte Stellen werden beim nächsten Lauf übersprungen. [Offene Vorschläge](data/sichtung.csv) enthält derzeit nur die Kopfzeile.

### Erster Durchgang

Die folgenden buchbezogenen Abschnitte dokumentieren die ursprünglichen Arbeitsschritte vor der Zusatzprüfung. Aktuelle Zahlen je Buch stehen im [Bearbeitungsstand](https://retoweber.info/bible-parallelism/#plan).

Die letzten 15 Bücher umfassen 10.360 Verse. Die 140 neu erfassten Analysen enthalten 277 Wortpaare und 17 Zuordnungen mit Wortgruppen. Schwerpunkte sind Jakobs Segen, Bileams Sprüche, Deboras Lied, Hannas Gebet und die aramäischen Lobpreisungen in Daniel.

| Buch | Verse | Verse mit Zuordnung | Analysen |
|---|---:|---:|---:|
| [1. Mose](data/1-mose-verse.csv) | 1533 | 19 | 23 |
| [3. Mose](data/3-mose-verse.csv) | 859 | 5 | 5 |
| [4. Mose](data/4-mose-verse.csv) | 1288 | 13 | 14 |
| [Josua](data/josua-verse.csv) | 658 | 5 | 5 |
| [Richter](data/richter-verse.csv) | 618 | 14 | 17 |
| [Rut](data/rut-verse.csv) | 85 | 4 | 5 |
| [1. Samuel](data/1-samuel-verse.csv) | 810 | 12 | 14 |
| [1. Könige](data/1-könige-verse.csv) | 816 | 5 | 5 |
| [2. Könige](data/2-könige-verse.csv) | 719 | 5 | 5 |
| [1. Chronik](data/1-chronik-verse.csv) | 942 | 11 | 11 |
| [2. Chronik](data/2-chronik-verse.csv) | 822 | 8 | 8 |
| [Esra](data/esra-verse.csv) | 280 | 5 | 5 |
| [Nehemia](data/nehemia-verse.csv) | 406 | 7 | 7 |
| [Ester](data/ester-verse.csv) | 167 | 3 | 4 |
| [Daniel](data/daniel-verse.csv) | 357 | 10 | 12 |

In 4. Mose 24,17 stehen [Stern und Zepter](https://retoweber.info/bible-parallelism/#wort/H3556) für kommende Herrschaft. In Richter 5,25 entspricht der Bitte um Wasser die Gabe von Milch. Solche Beziehungen gelten für den jeweiligen Kontext.

Die Versverzeichnisse nennen bei 4. Mose 26,1, 1. Samuel 20,42, 1. Könige 22,43 und 1. Chronik 12,4 jeweils zwei MT-Stellen. Bei Nehemia 7,68 fehlt ein entsprechender OSHB-Vers. Das MT-Feld bleibt leer. Ab 7,69 wird die verschobene Zählung berücksichtigt. Daniel 4,3 entspricht MT 3,33.

## Quellen des Alten Testaments

* [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901), Daniel Owens und David Troidl, Westminster Leningrad Codex, Christopher V. Kimball. Wortformen ohne Trennschrägstriche, OSHB-Lemmata zu Strong-Nummern normalisiert. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Unrevidierte Elberfelder 1905](https://api.getbible.net/v2/elberfelder1905.json), GetBible, Version 1.6, Public Domain. Verszählung dieser digitalen Ausgabe. Die Versglieder wurden für die Analyse getrennt.

## Wortverzeichnis des Alten Testaments

[Wörter auswählen](https://retoweber.info/bible-parallelism/#wort/H6666) · [Bibelstellen](https://retoweber.info/bible-parallelism/#verses) · [Stand je Buch](https://retoweber.info/bible-parallelism/#plan)

Die AT-Ansicht gruppiert 1.781 auswählbare Strong-Nummern aus 39 Büchern nach ihren belegten Beziehungen. Deutsch ist voreingestellt. Hebräische und aramäische Wortformen können eingeblendet werden. Die Formen stammen aus den Belegen und sind keine normalisierten Wörterbucheinträge. Die deutschen Stichwörter sind kontextabhängige Kurzglossen. Die Suche liest Zuordnungen in beiden Richtungen und zählt jede Belegstelle je Gruppe einmal. Die Kategorien unterscheiden sich nach Kontext. Eine Wortgruppe wird zusammen angezeigt und nicht in ungesicherte Einzelpaare aufgelöst. Eine reine grammatische Übereinstimmung, ein Zusatz ohne Gegenstück oder das Vorkommen im selben Fragment erzeugen keine Wortbeziehung.

## 5. Mose, 2. Mose und 2. Samuel

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare |
|---|---:|---:|---:|---:|
| [5. Mose](data/5-mose-verse.csv) | 959 | 34 | 39 | 3 |
| [2. Mose](data/2-mose-verse.csv) | 1.213 | 33 | 30 | 5 |
| [2. Samuel](data/2-samuel-verse.csv) | 695 | 30 | 32 | 2 |

Die Versverzeichnisse sind vollständig. Die 111 fachlich ungeprüften Analysen konzentrieren sich auf Lieder, Segenssprüche und Klagen. Sie enthalten 226 Wortpaare und vier Beziehungen mit Wortgruppen. Die Suche akzeptiert etwa „5. Mose 32,1“, „Dtn 32,1“ und „2Sam 22,29“. Sie folgt der Elberfelder Zählung. So steht Davids Klage um Absalom in 2. Samuel 18,33 (MT 19,1).

* In 2. Mose 15,13 führt Gott das Volk durch seine [Güte](https://retoweber.info/bible-parallelism/#wort/H2617) und durch seine Stärke. Die beiden Eigenschaften übernehmen dieselbe Rolle in der Beschreibung der Rettung.
* In 5. Mose 30,19 entspricht Leben dem Segen und Tod dem Fluch. Innerhalb der beiden Reihen stehen jeweils Gegensätze.
* In 2. Samuel 22,15 erscheint der Blitz als Gegenstück zu den Pfeilen im ersten Versglied.

## Haggai, Maleachi und Hesekiel

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare |
|---|---:|---:|---:|---:|
| [Haggai](data/haggai-verse.csv) | 38 | 20 | 14 | 8 |
| [Maleachi](data/maleachi-verse.csv) | 55 | 25 | 23 | 3 |
| [Hesekiel](data/hesekiel-verse.csv) | 1.273 | 94 | 90 | 12 |

Die 150 Kandidaten enthalten 326 Wortpaare und 15 Beziehungen mit Wortgruppen. Die drei Buchdateien beschreiben alle Zuordnungen einzeln. In Hesekiel liegt der Schwerpunkt auf Klageliedern, Bildreden und Verheißungen. Einige Einträge in Kapitel 40–48 zeigen formale Wiederholungen in Baubeschreibungen. Die Auswahl ist vorläufig und fachlich ungeprüft. Die Versverzeichnisse führen auch die Stellen ohne Zuordnung auf.

Die Suche folgt der Elberfelder Datei. Maleachi 4,1–6 entspricht MT 3,19–24. Hesekiel 20,45–49 entspricht MT 21,1–5 und Hesekiel 21,1–32 entspricht MT 21,6–37.

* In Haggai 1,10 hält der Himmel den Tau zurück und die Erde ihren Ertrag. Das gemeinsame Verb verbindet Ursache und Wirkung.
* In Maleachi 2,7 entspricht der [Erkenntnis](https://retoweber.info/bible-parallelism/#wort/H1847) auf den Lippen des Priesters das Gesetz, das man aus seinem Mund sucht.
* In Hesekiel 18,31 und 36,26 stehen [Herz](https://retoweber.info/bible-parallelism/#wort/H3820) und Geist parallel. Die Aufforderung zur Erneuerung wird im zweiten Text zur Zusage.

## Obadja, Jona und Sacharja

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare |
|---|---:|---:|---:|---:|
| [Obadja](data/obadja-verse.csv) | 21 | 14 | 13 | 2 |
| [Jona](data/jona-verse.csv) | 48 | 27 | 16 | 12 |
| [Sacharja](data/sacharja-verse.csv) | 211 | 66 | 59 | 11 |

Die 113 Vorschläge enthalten 219 Wortpaare und neun Beziehungen mit Wortgruppen. Für diese Bücher stammen alle Einträge aus den Einzelbeschreibungen in obadja.txt, jona.txt und sacharja.txt. Auch Wiederholungen in der Erzählung sind als Verspaare erfasst. Die Auswahl ist vorläufig und fachlich ungeprüft.

Die Suche akzeptiert „Obadja 15“ und „Obadja 1,15“. In der hebräischen Zählung entspricht Jona 1,17 dem Vers 2,1 und Jona 2,1–10 den Versen 2,2–11. Sacharja 1,18–21 entspricht MT 2,1–4 und Sacharja 2,1–13 entspricht MT 2,5–17.

* In Obadja 1,7 entsprechen den Männern des Bundes die Männer des Friedens. Die Elberfelder übersetzt die Gruppen mit „Bundesgenossen“ und „Freunde“.
* [Hören H8085](https://retoweber.info/bible-parallelism/#wort/H8085) entspricht in Jona 2,2 dem Antworten. In Sacharja 7,13 kehren Rufen und verweigertes Hören mit vertauschten Rollen wieder.
* Sacharja 8,21–22 nennt erst das Anflehen, dann das Suchen. Im nächsten Vers kehrt sich die Reihenfolge um.

## Joel, Nahum und Zephanja

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare |
|---|---:|---:|---:|---:|
| [Joel](data/joel-verse.csv) | 73 | 39 | 43 | 2 |
| [Nahum](data/nahum-verse.csv) | 47 | 27 | 33 | 0 |
| [Zephanja](data/zephanja-verse.csv) | 53 | 29 | 33 | 5 |

Die Auswahl umfasst 116 Kandidaten mit 210 Wortpaaren und 17 Beziehungen mit Wortgruppen. Alle sind in den drei Buchdateien einzeln beschrieben. Die Verzeichnisse enthalten auch Verse ohne Zuordnung. Weitere Parallelismen sind möglich, die Deutungen sind fachlich ungeprüft.

Die Suche folgt der Elberfelder Zählung. Joel 2,28–32 entspricht MT 3,1–5, das deutsche Kapitel 3 dem hebräischen Kapitel 4. Nahum 1,15 entspricht MT 2,1 und Nahum 2,1–13 entspricht MT 2,2–14. Die Buchstaben a und b unterscheiden mehrere Analysen desselben Verses.

* [Träume H2472](https://retoweber.info/bible-parallelism/#wort/H2472) stehen in Joel 2,28 neben Gesichten, also Visionen. In Joel 3,10 kehrt sich die Richtung des Umschmiedens aus Micha 4,3 um.
* Nahum 2,10 stellt das zerfließende Herz und die wankenden Knie als körperliche Zeichen der Furcht nebeneinander.
* In Zephanja 3,14 und 3,17 wechseln die Rollen. Zuerst soll die Stadt jubeln, dann jubelt Gott über sie.

## Jeremia, Habakuk und Prediger

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare | Regelgestützt |
|---|---:|---:|---:|---:|---:|
| [Jeremia](data/jeremia-verse.csv) | 1.364 | 210 | 39 | 4 | 168 |
| [Habakuk](data/habakuk-verse.csv) | 56 | 33 | 30 | 2 | 4 |
| [Prediger](data/prediger-verse.csv) | 222 | 85 | 39 | 2 | 53 |

Die 341 Kandidaten enthalten 533 Wortpaare und zwei Zuordnungen mit Wortgruppen. Alle 1.642 Verse stehen in den Verzeichnissen. Bei Jeremia konzentriert sich die Auswahl auf poetische Reden und Klagen. Die Kapitel 26–29, 32, 34–45 und 52 bleiben in diesem Durchgang von der automatischen Suche ausgenommen. In allen drei Büchern setzt ein automatischer Vorschlag mindestens eine lexikalische Verbindung voraus. Gerade Wiederholungen können auch außerhalb von Parallelismen auftreten. Eine fachliche Überprüfung steht aus.

Die Referenzen folgen der Elberfelder Datei. Jeremia 9,1 entspricht MT 8,23 und Jeremia 9,2–26 entspricht MT 9,1–25. Prediger 5,1 entspricht MT 4,17 und Prediger 5,2–20 entspricht MT 5,1–19. Die irreführende Klammerangabe H6:11 bei Prediger 6,12 wurde anhand des Textes überprüft. Die Frage nach dem Guten im Leben steht in beiden Texten in 6,12.

Die Buchstaben a und b in den Kennungen unterscheiden zwei Analysen im selben Vers. Damit sind alle 14 Gegensatzpaare aus Prediger 3,2–8 einzeln auffindbar. Die Buchdateien jeremia.txt, habakuk.txt und prediger.txt verwenden das Format der vorhergehenden vier Bücher. Ein leeres Wortpaarfeld bei Habakuk 3,17–18 kennzeichnet den Kontrast zwischen ausbleibendem Ertrag und bleibender Freude auf der Ebene der ganzen Aussagen.

* [Nieren H3629](https://retoweber.info/bible-parallelism/#wort/H3629) stehen in Jeremia 17,10 neben dem Herzen und in 12,2 dem Mund gegenüber.
* [Hören H8085](https://retoweber.info/bible-parallelism/#wort/H8085) entspricht in Habakuk 1,2 dem Retten. Der zweite Ruf verdeutlicht, welche Antwort der Sprecher erwartet.
* [Weisheit H2451](https://retoweber.info/bible-parallelism/#wort/H2451) verhält sich in Prediger 2,13 zur Torheit wie Licht zur Finsternis.

## Hohelied, Amos, Hosea und Micha

| Buch | Verse erfasst | Verse mit Zuordnung | Einzelanalysen | Verspaare | Regelgestützt |
|---|---:|---:|---:|---:|---:|
| [Hohelied](data/hohelied-verse.csv) | 117 | 53 | 34 | 5 | 16 |
| [Amos](data/amos-verse.csv) | 146 | 88 | 29 | 14 | 39 |
| [Hosea](data/hosea-verse.csv) | 197 | 85 | 28 | 5 | 54 |
| [Micha](data/micha-verse.csv) | 105 | 55 | 27 | 1 | 28 |

Der erste Durchgang ergibt 280 Kandidaten mit 441 Wortpaaren und sechs Wortgruppenpaaren. Die Verzeichnisse führen auch die Verse ohne Treffer auf. Die Einzelanalysen und Verspaare stehen in den vier nach den Büchern benannten Textdateien. Die wiederkehrende Zahlenfolge in Amos 1–2 wird mit einer gemeinsamen Vorlage erfasst. Amos 2,6a bezeichnet die Zahlenfolge, Amos 2,6 den anschließenden Vergleich der Kaufpreise. Die automatische Suche nutzt hebräische Akzente, deutsche Satzgrenzen, Wiederholungen und die vorhandenen Wortlisten. Sie ist unvollständig und kann auch einfache Satzfolgen als Parallelismus werten.

Die Stellenangaben folgen der Elberfelder Datei. Die Zuordnung zur OSHB erfolgt nach Versfolge, kontrolliert anhand der vorhandenen hebräischen Zählhinweise. Hohelied 6,13 entspricht MT 7,1. In Hohelied 4,10 und 4,13 stehen am Ende bereits Wörter des nächsten hebräischen Verses. Die Einzelanalysen der vier betroffenen Verse verwenden nur die übereinstimmenden Ausschnitte. Weitere Verschiebungen beginnen in Hosea 1,10, 11,12 und 13,16 sowie in Micha 5,1.

### Beispiele für unerwartete Beziehungen

* [Geist und Odem](https://retoweber.info/bible-parallelism/#wort/H7307) stehen in Hiob 32,8 und 33,4 parallel. Im einen Vers geht es um Verstehen, im anderen um Leben.
* [Erkenntnis](https://retoweber.info/bible-parallelism/#wort/H1847) entspricht in Sprüche 9,10 der Gottesfurcht und in Hosea 6,6 der mit „Frömmigkeit“ übersetzten Güte. Die beiden Stellen beleuchten unterschiedliche Aspekte des Erkennens.
* [Licht und Freude](https://retoweber.info/bible-parallelism/#wort/H216) teilen sich in Psalm 97,11 das Verb „gesät“. Die Suche führt diese bildliche Verbindung unter Entsprechung.

## Klagelieder 1–5

[Versverzeichnis](data/klagelieder-verse.csv) · [Auge H5869](https://retoweber.info/bible-parallelism/#wort/H5869)

Von 154 Versen sind 149 mindestens einer Analyse zugeordnet. Für 3,3, 3,6, 3,45, 3,46 und 4,10 bleibt die Zuordnung offen. Die 168 Kandidaten umfassen 115 Vergleiche innerhalb eines Verses und 53 zwischen Versen. Hinzu kommen 230 Wortpaare und 67 Beziehungen mit Wortgruppen. Die Auswahl und die Einstufung der Sicherheit sind vorläufig und fachlich ungeprüft.

In 3,48–49 wiederholt sich „Auge“. Die Verben „rinnt“ und „ergießt sich“ führen das Bild fort. In 4,9 gibt die Elberfelder dasselbe hebräische Lemma mit „Erschlagenen“ und „Getöteten“ wieder. Die Wiederholung bezieht sich auf das hebräische Wort.

`klagelieder.txt` folgt dem Format von `jesaja-details.txt`. In `klagelieder-paare.txt` beginnen die Wortpositionen für jeden der beiden Verse bei 1. Bei nicht benachbarten Versen bezeichnet der Strich nur die beiden genannten Verse.

## Jesaja 1–66

[Versverzeichnis](data/jesaja-verse.csv) · [Zion H6726](https://retoweber.info/bible-parallelism/#wort/H6726)

Die Datei enthält alle 1.292 Verse der deutschen Ausgabe. 877 Verse gehören zu mindestens einem der 901 Kandidaten. 86 Einzelanalysen, 38 Vergleiche zwischen Versen und 777 automatisch erzeugte Vorschläge bilden den ersten Durchgang. 86 Kandidaten sind hoch, 454 mittel und 361 niedrig eingestuft. Die 835 Wortzuordnungen und 33 Wortgruppen enthalten auch Wiederholungen. Manche hebräischen Partikeln tragen keine eigene Strong-Nummer. Das Wortregister setzt auf beiden Seiten mindestens eine Nummer voraus.

Bei langen Versen zeigen Einzelanalysen den jeweils untersuchten Ausschnitt. Die vollständige deutsche Fassung steht im Versverzeichnis. Der automatische Durchlauf lässt Erzählprosa in Kapitel 36–39 weitgehend aus und berücksichtigt dort gezielt Gebete, Reden und Lieder. Ein fehlender Treffer schließt weitere Parallelismen nicht aus. Die Wortfelder und Satzgrenzen sind fachlich ungeprüft.

Die Suche folgt der deutschen Verszählung. Jesaja 9,1 entspricht MT 8,23. Jesaja 9,2–21 entspricht MT 9,1–20. Die deutschen Verse 63,19 und 64,1 teilen sich MT 63,19. Die Zählung verschiebt sich für den Rest von Kapitel 64 um einen Vers. Bei 8,21–22 wechselt die Versgrenze innerhalb des Satzes. Die Buchstaben a und b markieren hier die zugeordneten Teilverse. Eine abweichende Klammerangabe in 7,25 wurde entfernt.

Die Datei jesaja-details.txt speichert die deutsche Referenz, die hebräischen Wortgrenzen, deutsche Textmarken, Typ, Begründung und Zuordnungen. Die verkürzte Angabe nennt die letzte Wortposition von A. Die dreiteilige Angabe enthält Anfang von A, Ende von A und Ende von B. Die Zählung beginnt bei 1. jesaja-paare.txt enthält die Vergleiche zwischen Versen. Bei nicht aufeinanderfolgenden Versen werden nur die beiden angegebenen Stellen verglichen.

## Hiob 1–42

[Versverzeichnis](data/hiob-verse.csv) · [Allmächtiger H7706](https://retoweber.info/bible-parallelism/#wort/H7706)

Alle 1.070 Verse sind im Verzeichnis erfasst. 837 Verse gehören zu mindestens einem der 854 Kandidaten. 75 Einzelanalysen, 21 Verspaare und 758 regelgestützte Vorschläge ergeben den ersten Durchgang. Die Sicherheit ist 75-mal hoch, 225-mal mittel und 554-mal niedrig. Auf Wortebene gibt es 403 Zuordnungen und 31 Beziehungen zwischen Wortgruppen. Die Erzählabschnitte in Kapitel 1–2 und ab 42,7 sind von der automatischen Paarbildung ausgenommen. Einzelne Aussagen der Figuren sind gesondert analysiert.

Die Suche und die Kapitelfilter folgen der Elberfelder Datei. Hiob 41,1–8 entspricht in der OSHB Hiob 40,25–32. Die deutschen Verse 41,9–34 entsprechen 41,1–26. Abweichende Klammerangaben der GetBible-Datei werden im Text ausgeblendet. In 36,27–28 und 38,6–7 liegen Versgrenzen innerhalb des jeweils anderen Verses. Das Verzeichnis kennzeichnet die Teilverse. Bei 21,23 und 21,25 werden die beiden Endpunkte verglichen.

Die Dateien hiob-details.txt und hiob-paare.txt enthalten die Einzelanalysen und versübergreifenden Bezüge. hiob-lexikon.txt ergänzt die Wortlisten für Hiob. Die automatische Gliederung nutzt dieselben hebräischen Akzente und deutschen Satzgrenzen wie bei den Psalmen. Gleichartige Wortformen, Bildsprache und rhetorische Fragen erfordern eine weitere fachliche Prüfung.

## Psalmen 1–150

Im [Versverzeichnis](data/psalmen-verse.csv) sind alle 2.461 Verse der deutschen Ausgabe enthalten. 1.843 Verse sind mindestens einem der 1.864 Kandidaten zugeordnet. 31 Paare verbinden verschiedene Verse, darunter Kehrverse. Bei getrennten Stellen werden nur die Endpunkte verglichen. 81 Einträge wurden einzeln analysiert, 30 weitere als Verspaare beschrieben und 1.753 regelgestützt erzeugt. 80 Kandidaten sind hoch, 614 mittel und 1.170 niedrig eingestuft. Die übrigen Verse können unerkannte Parallelismen enthalten.

Die Zuordnung berücksichtigt die Überschriften in der hebräischen Zählung und die Teilung von MT Psalm 13,6 in zwei deutsche Verse. In der Suche gilt die Nummerierung der deutschen GetBible-Datei. Die OSHB-Stelle steht jeweils beim Beleg. Die maschinelle Gliederung orientiert sich an hebräischen Akzenten und sucht in der deutschen Ausgabe eine nahe gelegene Satzgrenze. Die Zuordnung ist bei freier Wortfolge, mehrgliedrigen Versen, Anreden und Auslassungen besonders unsicher. Das Wortregister beruht auf Lemmata, Vergleichslisten und Einzelanalysen. Die maschinellen Hinweise sind keine fachlich geprüften Befunde.

Die Eingaben stehen in psalm-details.txt, psalm-paare.txt und psalm-lexikon.txt. Wortpositionen in den Detailzeilen beziehen sich auf den zugeordneten hebräischen Vers einschließlich eingebetteter Überschriften. glossen.txt ergänzt deutsche Stichwörter für das Verzeichnis. Die Dateien suche.json und woerter.json entstehen zusammen mit den Exporten bei jedem Build.

## Sprüche 1–31

[Alle 915 Verse](data/verse.csv) sind im Verzeichnis enthalten. 882 Verse sind an mindestens einem Kandidaten beteiligt. 33 Verse haben keine eigene Zuordnung. Überschriften und einfache Sätze ohne erkennbares Gegenstück gehören dazu.

Die 899 Kandidaten umfassen 859 Gliederungen innerhalb eines Verses und 40 Verspaare. Bei Sprüche 9,4 und 9,16 werden nur die beiden Einladungen verglichen. Die Verse dazwischen gehören nicht zum Paar. Die früheren sieben Psalmenbeispiele sind jetzt im Psalmenbestand enthalten.

| Bearbeitung | Anzahl | Verfahren |
|---|---:|---|
| Einzelanalyse | 79 | Individuelle KI-Erklärung und Wortzuordnungen in analyse.txt und details.txt |
| Verspaar | 39 | Individuelle Beschreibung, Wortzuordnungen überwiegend aus Wortlisten |
| Regelgestützt | 781 | Vorgegebene Gliederung und Typisierung in glieder.txt, automatische Auswertung von Lemmata, Wortfeldern und Wortarten |

Alle Zuordnungen sind Vorschläge ohne fachliche Prüfung. Die weite Kandidatenauswahl umfasst auch Folgen, Begründungen und Ergänzungen, deren Einordnung als poetischer Parallelismus unsicher ist. Weitere Paare können fehlen. Die 31 Kapitel haben einen ersten Durchgang erhalten.

### Suche und Daten

[JSON](data/parallelismen.json) enthält die Wort-IDs. [CSV](data/parallelismen.csv) enthält eine Zeile pro Zuordnung. Die Suche berücksichtigt beide Seiten. Ein Klick auf eine verknüpfte Strong-Nummer öffnet deren Wortansicht. Für semantische Vergleiche empfiehlt sich die Ebene **Wort / Wortgruppe**. Die Suche nach einer Stelle wie `26,4` umfasst auch Verspaare mit diesem Endpunkt.

* **Wort und Wortgruppe** enthalten 653 Zuordnungen in den Sprüchen, einschließlich Wiederholungen und Auslassungen. Die Glossen bezeichnen mögliche Bedeutungen im Kontext.
* **Fragment** enthält die hebräischen Wortfolgen zu beiden Gliedern. Die Beziehung gilt jeweils für die Aussage als Ganzes.
* **Form** verzeichnet 444 mögliche grammatische Entsprechungen. Das Verfahren vergleicht gleiche Wortartfolgen oder einzeln vorkommende Wortarten. Daraus lässt sich keine Gleichheit der Bedeutung ableiten.

Die Sicherheit bezieht sich auf das ganze Paar. Hoch steht für eine deutliche individuell analysierte Struktur, mittel für Verspaare, mehrdeutige Einzelanalysen oder lexikalische Hinweise. Niedrig markiert regelgestützte Vorschläge ohne passenden lexikalischen Treffer. Diese Einstufung ist keine statistische Wahrscheinlichkeit. Insbesondere bei mehrgliedrigen Versen kann die Abgrenzung abweichen. Die hebräische Trennung nutzt den Atnach mit stellenspezifischen Anpassungen. Die deutsche Übersetzung kann Wörter umstellen. OSHB-Wörter ohne numerisches Lemma erhalten keinen erfundenen Code.

## AT-Daten reproduzieren

Python 3 benötigt das [OSHB-Archiv](https://github.com/openscriptures/morphhb/archive/db6c5c9b46b8f39346f10915ddb1a70dcd429901.zip) und die oben verlinkte GetBible-Datei.

    python build.py hb.zip elb.json
    python test.py
    python -m http.server 8080

In glieder.txt steht je Kapitel ein Kürzel pro Vers. Die Kürzel entsprechen der Tabelle types in expand.py. Eine Zahl wählt die nummerierte Satzzeichengrenze, @ ein Anfangswort von B und ein Minuszeichen lässt den Vers als Einzelpaar aus. verse.txt ergänzt übergreifende Stellen. wortfelder.txt enthält die Vergleichslisten. In details.txt zählen Wortpositionen ab 1 im MT-Vers, bei Verspaaren beginnt B erneut bei 1. Der frühere Pilot in analyse.txt zählt nur Wörter mit numerischem Lemma.
