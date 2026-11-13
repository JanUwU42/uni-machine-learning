#!/bin/sh
# Führt die gesamte Analyse aus und schreibt alle Ergebnisse (Abbildungen, Kennzahlen,
# Protokolle, Vorhersagedateien) in den Ordner ergebnisse/. Laufzeit: einige Minuten.
set -e
cd "$(dirname "$0")"
PY=../.venv/bin/python
D=../material/DatenDataMiningAufgabe
E=${1:-ergebnisse}
mkdir -p "$E"
$PY analyse/01_exploration.py    $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv "$E"
$PY analyse/02_parameterwahl.py  $D/DMAufgabeTrainingsdaten.csv "$E" | tee "$E/protokoll_02_parameterwahl.txt"
$PY analyse/03_training.py       $D/DMAufgabeTrainingsdaten.csv "$E" | tee "$E/protokoll_03_training.txt"
$PY analyse/04_vorhersage.py     $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv "$E" | tee "$E/protokoll_04_vorhersage.txt"
$PY analyse/05_prozessdiagramm.py "$E"
if [ "$E" = ergebnisse ]; then
  (cd analyse && ../../.venv/bin/jupyter nbconvert --to notebook --execute --inplace betrug_vorhersage.ipynb \
    && ../../.venv/bin/jupyter nbconvert --to html betrug_vorhersage.ipynb --output-dir ../ergebnisse)
fi
