# Parallelismen im Alten Testament

[Zur Wortsuche und zum Bearbeitungsstand](https://retoweber.info/bible-parallelism/)

Untersucht werden Parallelismen innerhalb von Versen und zwischen benachbarten Versen. Eine Zuordnung gilt für die konkrete Stelle. Auch in antithetischen Versen können zwei Wörter dieselbe Rolle spielen, ohne Gegensätze zu sein.

## Quellen

* [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901), Daniel Owens und David Troidl, Westminster Leningrad Codex, Christopher V. Kimball. Wortformen ohne Trennschrägstriche, OSHB-Lemmata zu Strong-Nummern normalisiert. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Unrevidierte Elberfelder 1905](https://api.getbible.net/v2/elberfelder1905.json), GetBible, Version 1.6, Public Domain. Verszählung dieser digitalen Ausgabe. Die Versglieder wurden für die Analyse getrennt.

## Sprüche 1–31

[Alle 915 Verse](data/verse.csv) sind im Verzeichnis enthalten. 882 Verse sind an mindestens einem Kandidaten beteiligt. 33 Verse haben keine eigene Zuordnung. Überschriften und einfache Sätze ohne erkennbares Gegenstück gehören dazu.

Die 899 Kandidaten umfassen 859 Gliederungen innerhalb eines Verses und 40 Verspaare. Bei Sprüche 9,4 und 9,16 werden nur die beiden Einladungen verglichen. Die Verse dazwischen gehören nicht zum Paar. Zusätzlich bleiben sieben Beispiele aus den Psalmen erhalten.

| Bearbeitung | Anzahl | Verfahren |
|---|---:|---|
| Einzelanalyse | 79 | Individuelle KI-Erklärung und Wortzuordnungen in analyse.txt und details.txt |
| Verspaar | 39 | Individuelle Beschreibung, Wortzuordnungen überwiegend aus Wortlisten |
| Regelgestützt | 781 | Vorgegebene Gliederung und Typisierung in glieder.txt, automatische Auswertung von Lemmata, Wortfeldern und Wortarten |

Alle Zuordnungen sind Vorschläge ohne fachliche Prüfung. Die weite Kandidatenauswahl umfasst auch Folgen, Begründungen und Ergänzungen, deren Einordnung als poetischer Parallelismus unsicher ist. Weitere Paare können fehlen. Die 31 Kapitel haben einen ersten Durchgang erhalten.

### Suche und Daten

[JSON](data/parallelismen.json) enthält die Wort-IDs. [CSV](data/parallelismen.csv) enthält eine Zeile pro Zuordnung. Die Suche berücksichtigt beide Seiten. Ein Klick auf eine Strong-Nummer durchsucht alle Kapitel. Für semantische Vergleiche empfiehlt sich die Ebene **Wort / Wortgruppe**. Die Suche nach einer Stelle wie `26,4` umfasst auch Verspaare mit diesem Endpunkt.

* **Wort und Wortgruppe** enthalten 653 Zuordnungen in den Sprüchen, einschließlich Wiederholungen und Auslassungen. Die Glossen bezeichnen mögliche Bedeutungen im Kontext.
* **Fragment** enthält die hebräischen Wortfolgen zu beiden Gliedern. Die Beziehung gilt jeweils für die Aussage als Ganzes.
* **Form** verzeichnet 444 mögliche grammatische Entsprechungen. Das Verfahren vergleicht gleiche Wortartfolgen oder einzeln vorkommende Wortarten. Daraus lässt sich keine Gleichheit der Bedeutung ableiten.

Die Sicherheit bezieht sich auf das ganze Paar. Hoch steht für eine deutliche individuell analysierte Struktur, mittel für Verspaare, mehrdeutige Einzelanalysen oder lexikalische Hinweise. Niedrig markiert regelgestützte Vorschläge ohne passenden lexikalischen Treffer. Diese Einstufung ist keine statistische Wahrscheinlichkeit. Insbesondere bei mehrgliedrigen Versen kann die Abgrenzung abweichen. Die hebräische Trennung nutzt den Atnach mit stellenspezifischen Anpassungen. Die deutsche Übersetzung kann Wörter umstellen. OSHB-Wörter ohne numerisches Lemma erhalten keinen erfundenen Code.

## Reproduktion

Python 3 benötigt das [OSHB-Archiv](https://github.com/openscriptures/morphhb/archive/db6c5c9b46b8f39346f10915ddb1a70dcd429901.zip) und die oben verlinkte GetBible-Datei.

    python build.py hb.zip elb.json
    python test.py
    python -m http.server 8080

In glieder.txt steht je Kapitel ein Kürzel pro Vers. Die Kürzel entsprechen der Tabelle types in expand.py. Eine Zahl wählt die nummerierte Satzzeichengrenze, @ ein Anfangswort von B und ein Minuszeichen lässt den Vers als Einzelpaar aus. verse.txt ergänzt übergreifende Stellen. wortfelder.txt enthält die Vergleichslisten. In details.txt zählen Wortpositionen ab 1 im MT-Vers, bei Verspaaren beginnt B erneut bei 1. Der frühere Pilot in analyse.txt zählt nur Wörter mit numerischem Lemma.
