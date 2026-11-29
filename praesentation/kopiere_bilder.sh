#!/bin/sh
# Stellt die Abbildungen für die Präsentation bereit:
#   public/bilder/       Catppuccin Mocha (dunkel) - wird hier neu erzeugt
#   public/bilder_hell/  helle Abbildungen (Teil I: dieselben wie in der Ausarbeitung)
set -e
cd "$(dirname "$0")/.."
D=material/DatenDataMiningAufgabe
A=teil1_datamining/analyse
Z=praesentation/.bilder_mocha
PY=.venv/bin/python
rm -rf praesentation/public/bilder praesentation/public/bilder_hell
mkdir -p praesentation/public/bilder praesentation/public/bilder_hell

# Teil I: Data Mining
export BETRUG_STIL=mocha
$PY $A/01_exploration.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY $A/03_training.py $D/DMAufgabeTrainingsdaten.csv $Z > /dev/null
$PY $A/04_vorhersage.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv $Z > /dev/null
$PY $A/05_prozessdiagramm.py $Z
cp $Z/*.png praesentation/public/bilder/
cp teil1_datamining/ergebnisse/*.png praesentation/public/bilder_hell/

# Teil II: Reinforcement Learning (Lernkurven aus den CSV-Dateien)
BETRUG_STIL=mocha $PY praesentation/bilder_teil2.py teil2_reinforcement/ergebnisse praesentation/public/bilder
BETRUG_STIL=hell  $PY praesentation/bilder_teil2.py teil2_reinforcement/ergebnisse praesentation/public/bilder_hell
