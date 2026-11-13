#!/bin/sh
# Übersetzt das Projekt ohne Eclipse in den Ordner bin/.
set -e
cd "$(dirname "$0")"
rm -rf bin && mkdir bin
javac --release 25 -encoding UTF-8 -nowarn -cp lib/TicTacToe.jar -d bin $(find rahmen_ersatz src -name '*.java')
cp src/tictactoe/spieler/gruppex/*.txt bin/tictactoe/spieler/gruppex/ 2>/dev/null || true
