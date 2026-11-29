# Ein selbstlernender Tic-Tac-Toe-Spieler

Semesterbegleitende Leistung, Teil II: Bestärkendes Lernen (Prof. Dr. Jürgen Priemer,
Westfälische Hochschule, WS 2026/27).

Gruppe: Jan Osing, Henning Franzen, Jonas Schierhold

## Abgabe

| Was | Wo |
|---|---|
| Ausarbeitung | `ausarbeitung/ausarbeitung.pdf` |
| Eclipse-Projekt mit dem gesamten Quelltext | `TicTacToeOsfrsch/` |
| Unser Spieler | `TicTacToeOsfrsch/src/tictactoe/spieler/osfrsch/Spieler.java` |
| Trainiertes Netz | `TicTacToeOsfrsch/src/tictactoe/spieler/osfrsch/wissen.txt` |
| Messergebnisse und Protokolle | `ergebnisse/` |

## Ergebnis in Kürze

Der Spieler lernt durch Partien gegen sich selbst (TD-Learning). Ein selbst geschriebenes
neuronales Netz (27 Eingaben, 72 verdeckte Neuronen, 1 Ausgabe) bewertet die Stellungen. Es werden
keine Spielbäume und keine Strategieregeln verwendet.

| Trainingspartien | Niederlagen gegen Zufallsgegner als X | als O | Zugfolgen, gegen die er verliert |
|---:|---:|---:|---:|
| 0 | 13,4 % | 40,9 % | 367 |
| 200.000 | 0,0 % | 0,5 % | 4,4 |
| 1.000.000 | 0,0 % | 0,0 % | 0 |

(Mittel über fünf Zufallsstartwerte.) Das mitgelieferte Netz wurde mit einer Million Partien
trainiert und verliert gegen keinen Gegner mehr, weder mit X noch mit O.

## Benutzung in Eclipse

1. *File > Import > General > Existing Projects into Workspace*, Ordner `TicTacToeOsfrsch` wählen.
   `lib/TicTacToe.jar` ist bereits eingebunden. Benötigt wird ein JDK ab Version 17 (entwickelt
   mit JDK 25 als Zielversion).
2. Wettkampf starten: `tictactoe.spieler.osfrsch.auswertung.Wettkampf` als *Java Application*
   ausführen. Das ist die Klasse `Wettkampf` aus dem Rahmenprogramm mit unserem Spieler:
   2.000 Partien gegen den Zufallsspieler, 200.000 Trainingspartien, wieder 2.000 Partien.
3. Eigener Wettkampf: `new Spieler("Name")` liefert den fertig trainierten Spieler (lädt
   `wissen.txt`), `Spieler.untrainiert("Name", startwert)` einen untrainierten.

Weitere Programme im Paket `tictactoe.spieler.osfrsch.auswertung`:

| Klasse | Zweck |
|---|---|
| `Training` | trainiert das mitgelieferte Netz (1 Mio. Partien) und speichert es |
| `Lernnachweis` | Lernkurve für Netz und Wertetabelle, fünf Startwerte |
| `Parameterstudie` | Netzgröße, Epsilon und Lernrate im Vergleich |
| `Vollpruefung` | zählt die Zugfolgen eines Gegners, gegen die der Spieler verliert |
| `Zustandszaehler` | zählt die möglichen Spielsituationen |

## Ohne Eclipse

```sh
TicTacToeOsfrsch/bauen.sh      # übersetzt nach TicTacToeOsfrsch/bin
java -cp TicTacToeOsfrsch/bin:TicTacToeOsfrsch/lib/TicTacToe.jar tictactoe.spieler.osfrsch.auswertung.Wettkampf
./ausfuehren.sh                # Training und alle Messungen, schreibt ergebnisse/ (rund 20 Minuten)
cd ausarbeitung && latexmk -pdf -jobname=ausarbeitung main.tex
```

## Hinweis zur JAR-Datei

`lib/TicTacToe.jar` enthält nur die Schnittstellen, die Beispielspieler und `Wettkampf`. Die
übrigen Klassen des Rahmenprogramms (`TicTacToe`, `Farbe`, `Zug`, `Spielfeld`, `Spielstand`,
`IllegalerZugException`, `AbbruchNachIterationen`, `AbbruchNachZeit`) liegen als unveränderte, von
Herrn Priemer bereitgestellte Quelltexte im Quellordner `TicTacToeOsfrsch/rahmen_quelltext/`.
Unser Spieler selbst benutzt aus dem Rahmenprogramm nur `Farbe`, `Zug`, `IllegalerZugException`
und die Schnittstellen.

## Paketname

Das Paket heißt `tictactoe.spieler.osfrsch`, gebildet aus den Nachnamen Osing, Franzen und
Schierhold nach dem Muster der Aufgabenstellung (dort `mamusch`).
