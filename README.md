# Parallelismen im Alten Testament

[Zur Wortsuche und zum Bearbeitungsstand](https://risajef.github.io/bible-parallelism/)

Untersucht werden Parallelismen innerhalb von Versen und zwischen benachbarten Versen. Eine Zuordnung gilt für die konkrete Stelle. Auch in antithetischen Versen können zwei Wörter dieselbe Rolle spielen, ohne Gegensätze zu sein.

## Quellen

* [Open Scriptures Hebrew Bible](https://github.com/openscriptures/morphhb/tree/db6c5c9b46b8f39346f10915ddb1a70dcd429901), Daniel Owens und David Troidl, Westminster Leningrad Codex, Christopher V. Kimball. Wortformen ohne Trennschrägstriche, OSHB-Lemmata zu Strong-Nummern normalisiert. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
* [Unrevidierte Elberfelder 1905](https://api.getbible.net/v2/elberfelder1905.json), GetBible, Version 1.6, Public Domain. Verszählung dieser digitalen Ausgabe. Die Versglieder wurden für die Analyse getrennt.

## Pilot

39 KI-Analysen mit 130 Zuordnungen, ohne fachliche Prüfung. Die Sicherheit ist eine qualitative Einschätzung des Parallelismus insgesamt. Die Glossen erläutern den Kontext. Bei Gruppen gehört die Beziehung zum gesamten Fragment. Eine Ellipse kennzeichnet ein mitgedachtes Element, ein Zusatz hat kein direktes Gegenstück.

[JSON](data/parallelismen.json) enthält die Wort-IDs. [CSV](data/parallelismen.csv) enthält eine Zeile pro Zuordnung. Die Suche berücksichtigt beide Seiten.

Erzeugung mit Python 3 und dem [OSHB-Archiv](https://github.com/openscriptures/morphhb/archive/db6c5c9b46b8f39346f10915ddb1a70dcd429901.zip) sowie der oben verlinkten GetBible-Datei.

    python build.py hb.zip elb.json
    python -m http.server 8080

In analyse.txt zählen Wortpositionen ab 1 im MT-Vers. 0 markiert ein fehlendes Gegenstück. Die Zuordnung der Versnummern in build.py gilt nur für diese Auswahl.
