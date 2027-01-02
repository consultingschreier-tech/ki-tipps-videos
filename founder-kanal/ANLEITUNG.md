# The Hard Chapter: Produktion eines Shorts

YouTube-Kanal **The Hard Chapter**, `@the-hard-chapter`. Unterzeile: "The part before the success."
Botschaft: Auch die Größten waren mal klein, wurden abgelehnt und standen kurz vorm Aufgeben. Sie haben weitergemacht.

Getrennt vom KI-Kanal (`../produktion/`). Alle Befehle in diesem Ordner. Zuerst `./setup.sh`.

## Inhalt
- Ausschließlich **Englisch**, 45 bis 55 Sekunden, etwa 130 bis 150 Wörter. Eine wahre Geschichte: Ein Unternehmen steht kurz vor dem Aus, dann kommt die eine Entscheidung.
- Aufbau: Hook mit Zahl, Ausgangslage, Krise, Wendepunkt, heutiger Stand. Die Marke fällt möglichst erst im letzten Satz.
- Jede Zahl mit mindestens einer guten Quelle belegen (`storys.md`). Strittiges weglassen oder als Darstellung kennzeichnen ("as he later told it").
- Keine erfundenen Zitate. Echte Personen nie porträtieren: Der Held ist immer die Kanalfigur. Keine Logos, Markennamen nur als Text.

## Stil (vom Kanalinhaber am 02.01.2027 freigegeben)
- Kino-Illustration: Lichtkegel, harter Licht-Schatten-Schnitt im Gesicht, Filmkorn, Vignette. Alles selbst gezeichnet, kein fremdes Material.
- Figuren: Held (blauer Anzug, rote Krawatte), Investor (`k:'inv'`, Zigarre), Mitarbeiter (`k:'ops'`, Brille), dritter Gründer (`k:'co'`, grüner Anzug, Bart), Frau (`k:'frau'`, Dutt).
- Farben: Blau = Nacht/Spannung, Rot = Rückschlag, Gold = Gewinn, Orange = Aufbruch.
- Alle 1 bis 3 Sekunden eine neue Einstellung. Schrift: Anton. Wichtiges zwischen y=100 und y=1650.
- Stimme: ElevenLabs "Alan - Deep YouTube Documentary Narrator" (`ezK7D7tSRUv1olFgpHa0`), Modell `eleven_v4`, 1 Aufnahme, Tempo 1.1.

## Ablauf je Video (`videos/NN-name/`)
1. Skript schreiben, Stimme erzeugen, als `stimme.mp3` ablegen (wird nicht ins Repository geladen).
2. `python3 engine/woerter.py videos/NN-name`, erkannten Text mit dem Skript vergleichen.
3. `plan.json` nach Vorbild 01 anlegen, dann `python3 engine/plan.py videos/NN-name`. Muss `ok` melden.
4. `szenen.js` nach Vorbild 02 oder 03: eine Funktion je Szene `(t,p)`, t = Sekunden seit Szenenbeginn, p = 0 bis 1. Kamera, Untertitel, Korn und Vignette kommen aus `engine/rahmen.js` (Folge 01 bringt sie noch selbst mit). Untertitel, die groß im Bild stehen: `OHNE.add('*TEXT*')`. Figuren und Requisiten: `engine/figuren.js`.
5. `sound.py` nach Vorbild 02, Klänge und Musik aus `engine/klang.py`, Geräusche über `a('szene',sekunde,klang(),lautstärke)`.
6. `python3 engine/render.py videos/NN-name test`, `kontrolle.jpg` ansehen, Fehler beheben.
7. `./bau.sh videos/NN-name ../../NN-Name.mp4`.

## Marke
`marke/`: Profilbild (800x800), Banner (2560x1440, Text in der sicheren Mitte). Anderer Name: `ban('NAME','UNTERZEILE')` in `marke.html`.
