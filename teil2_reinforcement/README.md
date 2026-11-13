# Ein selbstlernender Tic-Tac-Toe-Spieler

Semesterbegleitende Leistung, Teil II: Bestärkendes Lernen (Prof. Dr. Jürgen Priemer,
Westfälische Hochschule, WS 2026/27).

Gruppe: _Namen eintragen_

## Abgabe

| Was | Wo |
|---|---|
| Ausarbeitung | `ausarbeitung/ausarbeitung.pdf` |
| Eclipse-Projekt mit dem gesamten Quelltext | `TicTacToeGruppeX/` |
| Unser Spieler | `TicTacToeGruppeX/src/tictactoe/spieler/gruppex/Spieler.java` |
| Trainiertes Netz | `TicTacToeGruppeX/src/tictactoe/spieler/gruppex/wissen.txt` |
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

1. *File > Import > General > Existing Projects into Workspace*, Ordner `TicTacToeGruppeX` wählen.
   `lib/TicTacToe.jar` ist bereits eingebunden. Benötigt wird ein JDK ab Version 17 (entwickelt
   mit JDK 25 als Zielversion).
2. Wettkampf starten: `tictactoe.spieler.gruppex.auswertung.Wettkampf` als *Java Application*
   ausführen. Das ist die Klasse `Wettkampf` aus dem Rahmenprogramm mit unserem Spieler:
   2.000 Partien gegen den Zufallsspieler, 200.000 Trainingspartien, wieder 2.000 Partien.
3. Eigener Wettkampf: `new Spieler("Name")` liefert den fertig trainierten Spieler (lädt
   `wissen.txt`), `Spieler.untrainiert("Name", startwert)` einen untrainierten.

Weitere Programme im Paket `tictactoe.spieler.gruppex.auswertung`:

| Klasse | Zweck |
|---|---|
| `Training` | trainiert das mitgelieferte Netz (1 Mio. Partien) und speichert es |
| `Lernnachweis` | Lernkurve für Netz und Wertetabelle, fünf Startwerte |
| `Parameterstudie` | Netzgröße, Epsilon und Lernrate im Vergleich |
| `Vollpruefung` | zählt die Zugfolgen eines Gegners, gegen die der Spieler verliert |
| `Zustandszaehler` | zählt die möglichen Spielsituationen |

## Ohne Eclipse

```sh
TicTacToeGruppeX/bauen.sh      # übersetzt nach TicTacToeGruppeX/bin
java -cp TicTacToeGruppeX/bin:TicTacToeGruppeX/lib/TicTacToe.jar tictactoe.spieler.gruppex.auswertung.Wettkampf
./ausfuehren.sh                # Training und alle Messungen, schreibt ergebnisse/ (rund 20 Minuten)
cd ausarbeitung && latexmk -pdf -jobname=ausarbeitung main.tex
```

## Hinweis zur JAR-Datei

Die uns vorliegende `TicTacToe.jar` enthält nur die Schnittstellen, die Beispielspieler und
`Wettkampf`. Die Klassen `TicTacToe`, `Farbe`, `Zug`, `Spielfeld`, `Spielstand`,
`IllegalerZugException`, `AbbruchNachIterationen` und `AbbruchNachZeit` fehlen darin. Wir haben sie
nach dem Javadoc nachgebaut; sie liegen getrennt im Quellordner `TicTacToeGruppeX/rahmen_ersatz/`.
Liegt eine vollständige JAR-Datei vor: `lib/TicTacToe.jar` ersetzen, den Ordner `rahmen_ersatz`
löschen (und in Eclipse aus dem Build Path entfernen). Unser Spieler selbst benutzt aus dem
Rahmenprogramm nur `Farbe`, `Zug`, `IllegalerZugException` und die Schnittstellen.

## Paketname

Das Paket heißt vorläufig `tictactoe.spieler.gruppex`. Für das endgültige Gruppenkürzel in Eclipse
*Refactor > Rename* auf dem Paket ausführen (benennt auch das Unterpaket `auswertung` um) und den
Namen in `bauen.sh`, `ausfuehren.sh` und der Ausarbeitung anpassen.
