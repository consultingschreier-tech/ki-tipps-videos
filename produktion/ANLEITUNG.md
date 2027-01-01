# KI Tipps & Tricks: Produktion eines Shorts

Alle Befehle im Ordner `produktion/`. Zuerst `./setup.sh`.

## Inhalt
- Ausschließlich Deutsch, Du-Form, ein konkreter Nutzen pro Video, 25 bis 45 Sekunden (60 bis 100 Wörter).
- Zielgruppe: Einsteiger, Selbstständige, kleine Betriebe. Einfache Sprache, kein Fachjargon.
- Hook im ersten Satz (Ergebnis, Frage oder Widerspruch), danach höchstens 3 bis 4 Schritte, am Ende eine Frage oder „Folge mir“.
- Virale Videos liefern nur Thema und Hook-Muster. Nie Skript, Formulierungen, Clips, Musik oder Grafiken übernehmen, nie 1:1 übersetzen, keine Creator nennen.
- Jede Tatsachenbehauptung (Funktion, Preis, Zahl) an der Originalquelle prüfen. Keine erfundenen Ergebnisse, Zahlen, Kundenstimmen. Erfundene Beispiele sichtbar als „Beispiel“ kennzeichnen.
- Die 3 Videos einer Woche unterscheiden sich in Thema, Aufbau und Bildideen (kein Schablonen-Look).

## Ablauf je Video (`videos/NN-kurzname/`)
1. `text.json`: Liste der gesprochenen Sätze, Zahlen ausgeschrieben.
2. Stimme erzeugen, als `stimme.mp3` ablegen.
3. `python3 engine/zeiten.py videos/NN-kurzname` erzeugt Wortzeiten. Erkannten Text mit dem Skript vergleichen.
4. `szene.html` aus `videos/_vorlage/` kopieren und bauen. Vorbilder: 04, 05, 06. Unbedingt zuerst lesen.
5. `sfx.py`: nur Aufrufe wie `add(whoosh(),T[1][0]-.35,.2)`, `add(pop(620),g(2,1),.18)`, `add(thud(),g(3,0),.25)`. Vorbilder: 04 bis 06.
6. `python3 engine/render.py videos/NN-kurzname still 0.5 2 4 ...` (jeder Satz mindestens einmal, auch Übergänge), `kontrolle.jpg` ansehen, Fehler beheben.
7. `./bau.sh videos/NN-kurzname ../KI-Short-NN-Kurzname.mp4`, danach Stichprobe aus beiden fertigen Videos ansehen.

## Kanalname: immer zwei Fassungen
- Instagram und TikTok heißen `@ki.tipps_tricks`, YouTube heißt `@ki.tippsundtricks`.
- In `szene.html` immer `@ki.tipps_tricks` schreiben. `bau.sh` erzeugt automatisch zusätzlich `...-YouTube.mp4` mit dem YouTube-Namen.
- Facebook-Seite: „KI Tipps & Tricks“. Sie bekommt die Fassung mit `@ki.tipps_tricks`.
- In Metricool vier Posts je Video am selben Tag: Instagram, TikTok, YouTube (YouTube-Fassung) und Facebook (Reel). Uhrzeiten nach `posting-zeiten.md`. Für Facebook lässt sich der KI-Schalter über die Verbindung nicht setzen, deshalb steht im Facebook-Text „(Video und Stimme mit KI erstellt)“.
- Den Kanalnamen nicht sprechen lassen und nicht in Beschreibungen schreiben, die für beide Fassungen gelten.

## Bildsprache
- 1080x1920, 30 fps. Dunkelblauer Grund, einzelne helle Abschnitte über `frame(t,[[von,bis]])`, Blau, Orange, Weiß, Grün/Rot nur für richtig/falsch.
- Pro Satz eine starke 3D-Bildidee, die genau beim passenden Wort erscheint (`g(satz,wort)`). Alle 1,5 bis 3 Sekunden passiert etwas Neues.
- KI-Kachel `bot` als wiederkehrende Figur, Kanalname unten (siehe „Kanalname“).
- Wichtige Teile zwischen y=250 und y=1500 halten (darunter liegen die Bedienelemente der Apps).
- Keine Logos, Figuren oder nachgebauten Oberflächen fremder Marken. Markennamen nur als Text.

## Häufige Fehler
- Objekte bleiben stehen: `seek(t)` muss jedes Objekt in jedem Bild setzen (Größe 0 blendet aus).
- „Wort fehlt“: Zahl der Wortklassen in `caps` passt nicht zum Satz.
- Texte brechen um: `white-space:nowrap` und kleinere Schrift.
- Untertitel verdeckt: Objekte unterhalb von y=-330 (relativ zur Mitte) halten.
