# Betrugserkennung im Online-Handel

Semesterbegleitende Leistung, Teil Data Mining, im Modul „Projekte und Fallstudien in der
Wirtschaftsinformatik“ (Prof. Dr. Jürgen Priemer, Westfälische Hochschule, WS 2026/27).

Gruppe: _Namen eintragen_

## Abgabe

| Was | Datei |
|---|---|
| Ausarbeitung | `ausarbeitung/ausarbeitung.pdf` |
| Präsentation | `praesentation/praesentation.pdf` |
| Vorhersage (Teil d) | `ergebnisse/Klassifizierungsdaten_Vorhersage.csv` |
| Klassifizierungsdaten mit Vorhersage | `ergebnisse/Klassifizierungsdaten_mit_Vorhersage.csv` |
| Aufgabenstellung | `material/Aufgabenstellung_DataMining.pdf` |

## Ergebnis in Kürze

- **a)** Nur 1.746 von 30.000 Trainingsbestellungen (5,8 %) sind Betrug. Ein Modell, das immer „nein“
  sagt, hat 94,2 % Accuracy und findet keinen Betrug.
- **b)** `ANUMMER_01` bis `ANUMMER_10` enthalten den Warenkorb in breiter Form (85,6 % `NULL`).
  Umgeformt in eine lange Tabelle und in Warenkorb-Merkmale.
- **c)** Entscheidungsbaum, Random Forest und neuronales Netz, 20 % Test-Holdout (6.000 Bestellungen).

  | Stufe | Verfahren | Precision | Recall | Accuracy |
  |---|---|---:|---:|---:|
  | Basis | alle drei | – | 0,0 % | 94,2 % |
  | Ausgleich + Schwellenwert | Entscheidungsbaum | 18,5 % | 37,0 % | 86,9 % |
  | Ausgleich + Schwellenwert | Random Forest | 19,0 % | 41,3 % | 86,4 % |
  | Ausgleich + Schwellenwert | Neuronales Netz | 21,2 % | 34,7 % | 88,7 % |

  Verbesserungsmaßnahme: Klassengewichte bzw. Oversampling und ein per Kreuzvalidierung gewählter
  Schwellenwert. Alle Stufen stehen in `ergebnisse/c_testergebnisse.csv`.
- **d)** Random Forest mit Klassengewichten, Schwellenwert 0,52: 2.478 der 20.000 neuen Bestellungen
  werden als Betrug markiert.

## Aufbau

```
analyse/                 Python-Code
  features.py              Datenaufbereitung, Umformung der ANUMMER-Spalten
  modelle.py               die drei Verfahren (Basis und mit Klassenausgleich)
  stil.py                  Diagrammstil
  01_exploration.py        Teil a und b
  02_training.py           Teil c
  03_vorhersage.py         Teil d
  04_prozessdiagramm.py    Prozessdiagramm zu Teil d
  betrug_vorhersage.ipynb  Teil d als ausgeführtes Notebook
material/                Aufgabenstellung sowie Trainings- und Klassifizierungsdaten (CSV);
                         Vorlesungsunterlagen liegen nur lokal, nicht im Repo
ergebnisse/              Abbildungen, Kennzahlen, Protokolle, Vorhersagedateien
ausarbeitung/            LaTeX-Quelle und PDF
praesentation/           Slidev-Quelle und PDF (Catppuccin Mocha: style.css, setup/shiki.ts)
```

## Reproduktion

Python-Analyse (Laufzeit wenige Minuten, fester Zufallsstartwert):

```sh
python3 -m venv .venv
.venv/bin/pip install -r analyse/requirements.txt
D=material/DatenDataMiningAufgabe
.venv/bin/python analyse/01_exploration.py $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv ergebnisse
.venv/bin/python analyse/02_training.py    $D/DMAufgabeTrainingsdaten.csv ergebnisse
.venv/bin/python analyse/03_vorhersage.py  $D/DMAufgabeTrainingsdaten.csv $D/DMAufgabeKlassifizierungsdaten.csv ergebnisse
.venv/bin/python analyse/04_prozessdiagramm.py ergebnisse
(cd analyse && ../.venv/bin/jupyter nbconvert --to notebook --execute --inplace betrug_vorhersage.ipynb \
  && ../.venv/bin/jupyter nbconvert --to html betrug_vorhersage.ipynb --output-dir ../ergebnisse)
```

Ausarbeitung:

```sh
cd ausarbeitung && latexmk -pdf -jobname=ausarbeitung main.tex
```

Präsentation:

```sh
cd praesentation
npm install && npx playwright install chromium
./kopiere_bilder.sh                           # Abbildungen im Catppuccin-Mocha-Farbschema neu erzeugen (einige Minuten)
npm run dev                                   # Präsentieren im Browser (Sprechernotizen im Presenter-Modus)
npm run export                                # praesentation.pdf erzeugen
```
