#!/bin/sh
# Stellt die Abbildungen für die Präsentation bereit:
#   public/bilder/       Catppuccin Mocha (dunkel) - wird hier neu erzeugt
#   public/bilder_hell/  helle Abbildungen aus ergebnisse/ (dieselben wie in der Ausarbeitung)
set -e
cd "$(dirname "$0")/.."
D=../material/DatenDataMiningAufgabe
Z=praesentation/.bilder_mocha
PY=../.venv/bin/python
export BETRUG_STIL=mocha
$PY analyse/01_exploration.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY analyse/03_training.py $D/DMAufgabeTrainingsdaten.csv $Z > /dev/null
$PY analyse/04_vorhersage.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY analyse/05_prozessdiagramm.py $Z
rm -rf praesentation/public/bilder praesentation/public/bilder_hell
mkdir -p praesentation/public/bilder praesentation/public/bilder_hell
cp $Z/*.png praesentation/public/bilder/
cp ergebnisse/*.png praesentation/public/bilder_hell/
