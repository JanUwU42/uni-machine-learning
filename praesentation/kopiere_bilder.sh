#!/bin/sh
# Erzeugt alle Abbildungen im Catppuccin-Mocha-Farbschema für die Präsentation.
# (Die Ausarbeitung verwendet die hellen Abbildungen aus ergebnisse/.)
set -e
cd "$(dirname "$0")/.."
D=material/DatenDataMiningAufgabe
Z=praesentation/.bilder_mocha
PY=.venv/bin/python
export BETRUG_STIL=mocha
$PY analyse/01_exploration.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY analyse/02_training.py $D/DMAufgabeTrainingsdaten.csv $Z > /dev/null
$PY analyse/03_vorhersage.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY analyse/04_prozessdiagramm.py $Z
mkdir -p praesentation/public/bilder
cp $Z/*.png praesentation/public/bilder/
