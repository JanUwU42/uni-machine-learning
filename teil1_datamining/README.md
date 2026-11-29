# Betrugserkennung im Online-Handel

Semesterbegleitende Leistung, Teil Data Mining, im Modul „Projekte und Fallstudien in der
Wirtschaftsinformatik“ (Prof. Dr. Jürgen Priemer, Westfälische Hochschule, WS 2026/27).

Gruppe: Jan Osing, Henning Franzen, Jonas Schierhold

## Abgabe

| Was | Datei |
|---|---|
| Ausarbeitung | `ausarbeitung/ausarbeitung.pdf` |
| Präsentation (beide Teile) | `../praesentation/praesentation.pdf` |
| Vorhersage (Teil d) | `ergebnisse/Klassifizierungsdaten_Vorhersage.csv` |
| Klassifizierungsdaten mit Vorhersage | `ergebnisse/Klassifizierungsdaten_mit_Vorhersage.csv` |
| Aufgabenstellung | `../material/Aufgabenstellung_DataMining.pdf` |

## Ergebnis in Kürze

- **a)** Nur 1.746 von 30.000 Trainingsbestellungen (5,8 %) sind Betrug. Ein Modell, das immer „nein“
  sagt, hat 94,2 % Accuracy und findet keinen Betrug.
- **b)** `ANUMMER_01` bis `ANUMMER_10` enthalten den Warenkorb in breiter Form (85,6 % `NULL`).
  Umgeformt in eine lange Tabelle und in Warenkorb-Merkmale.
- **c)** Logistische Regression, Random Forest und neuronales Netz, 20 % Test-Holdout (6.000 Bestellungen).

  | Stufe | Verfahren | Precision | Recall | Accuracy |
  |---|---|---:|---:|---:|
  | 1 Basis | alle drei | nicht aussagekräftig (0 bis 7 gemeldete Bestellungen) | 0 bis 1,4 % | 94,2 % |
  | 2 Schwellenwert | Logistische Regression | 20,3 % | 35,2 % | 88,2 % |
  | 2 Schwellenwert | Random Forest | 20,6 % | 40,1 % | 87,5 % |
  | 2 Schwellenwert | Neuronales Netz | 19,7 % | 37,5 % | 87,5 % |

  Verbesserungsmaßnahmen: ein per Kreuzvalidierung gewählter Schwellenwert (Stufe 2), Klassengewichte
  bzw. Oversampling (Stufe 3) und beides zusammen (Stufe 4). Der Schwellenwert allein genügt; der
  Klassenausgleich bringt darüber hinaus nichts. Dasselbe gilt für das Undersampling aus der Vorlesung,
  das wir für alle drei Verfahren mit vier Anteilen verglichen haben (`ergebnisse/c_undersampling.csv`). Alle Stufen stehen in `ergebnisse/c_testergebnisse.csv`.
- **d)** Random Forest mit Schwellenwert 0,12: 2.246 der 20.000 neuen Bestellungen werden als Betrug
  markiert.

## Aufbau

```
ausfuehren.sh            führt die gesamte Analyse aus
analyse/                 Python-Code
  features.py              Datenaufbereitung, Umformung der ANUMMER-Spalten
  modelle.py               die drei Verfahren (Basis und mit Klassenausgleich)
  stil.py                  Diagrammstil
  01_exploration.py        Teil a und b
  02_parameterwahl.py      Teil c: Parameterwahl, Resampling-Varianten, Zufallsstartwerte
  03_training.py           Teil c: Training, Test, Wahl des Verfahrens
  04_vorhersage.py         Teil d
  05_prozessdiagramm.py    Prozessdiagramm zu Teil d
  betrug_vorhersage.ipynb  Teil d als ausgeführtes Notebook
../material/             Aufgabenstellung sowie Trainings- und Klassifizierungsdaten (CSV);
                         Vorlesungsunterlagen liegen nur lokal, nicht im Repo
ergebnisse/              Abbildungen, Kennzahlen, Protokolle, Vorhersagedateien
ausarbeitung/            LaTeX-Quelle, PDF und Screenshots des Notebooks
../praesentation/        Slidev-Quelle und PDF der gemeinsamen Präsentation (dunkel: Catppuccin Mocha, hell: Catppuccin Latte)
```

## Reproduktion

Python-Analyse (Laufzeit einige Minuten, fester Zufallsstartwert):

```sh
python3 -m venv ../.venv          # die Umgebung liegt eine Ebene höher im Repository
../.venv/bin/pip install -r analyse/requirements.txt
./ausfuehren.sh
```

Ausarbeitung:

```sh
(cd ../praesentation && npm install && npx playwright install chromium && node screenshots.mjs)   # Screenshots für den Anhang
cd ausarbeitung && latexmk -pdf -jobname=ausarbeitung main.tex
```

Präsentation:

```sh
cd ../praesentation
npm install && npx playwright install chromium
./kopiere_bilder.sh                           # Abbildungen für beide Farbschemata bereitstellen (einige Minuten)
npm run dev                                   # Präsentieren im Browser (Sprechernotizen im Presenter-Modus)
npm run export                                # praesentation.pdf (dunkel) und praesentation_hell.pdf erzeugen
```
