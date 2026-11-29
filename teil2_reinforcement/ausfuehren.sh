#!/bin/sh
# Übersetzt das Projekt, trainiert das ausgelieferte Netz und führt alle Auswertungen aus.
# Ergebnisse (CSV-Dateien und Protokolle) landen in ergebnisse/. Laufzeit: rund 20 Minuten.
set -e
cd "$(dirname "$0")"
P=TicTacToeOsfrsch
E=ergebnisse
A=tictactoe.spieler.osfrsch.auswertung
mkdir -p "$E"
"$P/bauen.sh"
J="java -cp $P/bin:$P/lib/TicTacToe.jar"
$J $A.Zustandszaehler | tee "$E/protokoll_zustaende.txt"
$J $A.Training "$P/src/tictactoe/spieler/osfrsch/wissen.txt" | tee "$E/protokoll_training.txt"
"$P/bauen.sh"   # kopiert das frisch trainierte Netz nach bin/
$J $A.Wettkampf | tee "$E/protokoll_wettkampf.txt"
$J $A.Lernnachweis "$E" | tee "$E/protokoll_lernnachweis.txt"
$J $A.Parameterstudie "$E" | tee "$E/protokoll_parameterstudie.txt"
