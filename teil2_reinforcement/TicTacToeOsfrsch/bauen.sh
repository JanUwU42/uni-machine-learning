#!/bin/sh
# Übersetzt das Projekt ohne Eclipse in den Ordner bin/.
set -e
cd "$(dirname "$0")"
rm -rf bin && mkdir bin
javac --release 25 -encoding UTF-8 -nowarn -cp lib/TicTacToe.jar -d bin $(find rahmen_quelltext src -name '*.java')
cp src/tictactoe/spieler/osfrsch/*.txt bin/tictactoe/spieler/osfrsch/ 2>/dev/null || true
