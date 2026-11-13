"""Teilaufgabe c), Vorarbeit: Parameterwahl und Zusatzversuche per Kreuzvalidierung.

Alles läuft nur auf dem Trainingsanteil (80 %, derselbe Split wie in 03_training.py); die
Testdaten werden hier nicht angefasst.

  1 Parameterwahl      - kleines Raster je Verfahren, Kriterium: AUC (schwellenwertunabhängig)
  2 Resampling         - neuronales Netz mit Oversampling, SMOTE und Undersampling
  3 Zufallsstartwerte  - wie stark schwanken die Ergebnisse mit dem Startwert?

Aufruf:  python analyse/02_parameterwahl.py <Trainingsdaten.csv> <ergebnisse/>
"""
import itertools
import sys
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.metrics import average_precision_score, f1_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split

from features import ZIEL, lade_daten
from modelle import PARAMETER, PARAMETER_AUSGLEICH, SEED, VERFAHREN, baue_modell

train_pfad, aus = sys.argv[1], Path(sys.argv[2])
aus.mkdir(parents=True, exist_ok=True)
d = lade_daten(train_pfad)
y = (d[ZIEL] == "ja").astype(int).to_numpy()
X_tr, _, y_tr, _ = train_test_split(d.drop(columns=[ZIEL]), y, test_size=0.20, stratify=y,
                                    random_state=SEED)
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
SCHWELLEN = np.round(np.arange(0.01, 0.951, 0.01), 2)
pd.set_option("display.width", 250)


def bewerte(modell):
    """Out-of-Fold-Vorhersage auf dem Trainingsanteil -> AUC, Average Precision, bester F1."""
    with warnings.catch_warnings(record=True) as meldungen:
        warnings.simplefilter("always", ConvergenceWarning)     # nicht konvergierte Läufe mitzählen
        p = cross_val_predict(modell, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
    f1 = [f1_score(y_tr, p >= s) for s in SCHWELLEN]
    return {"CV_AUC": roc_auc_score(y_tr, p), "CV_AP": average_precision_score(y_tr, p),
            "CV_F1": max(f1), "Schwellenwert": float(SCHWELLEN[int(np.argmax(f1))]),
            "Folds_nicht_konvergiert": sum(issubclass(m.category, ConvergenceWarning) for m in meldungen)}


# ------------------------------------------------------------------ 1 Parameterwahl
RASTER = {
    "Logistische Regression": {"C": [0.001, 0.01, 0.1, 1.0, 10.0]},
    "Random Forest": {"min_samples_leaf": [5, 20, 50, 100], "max_features": ["sqrt", 0.3]},
    "Neuronales Netz": {"hidden_layer_sizes": [(8,), (16,), (32,)],
                        "alpha": [0.1, 1.0, 3.0, 10.0]},
}
print("=== 1) Parameterwahl (5-fache Kreuzvalidierung auf 24.000 Trainingszeilen) ===")
zeilen = []
for verfahren in VERFAHREN:
    namen = list(RASTER[verfahren])
    for werte in itertools.product(*RASTER[verfahren].values()):
        parameter = dict(zip(namen, werte))
        zeilen.append({"Verfahren": verfahren, "Parameter": str(parameter),
                       "in_modelle_py": parameter == PARAMETER[verfahren],
                       **bewerte(baue_modell(verfahren, ausgleich=False, parameter=parameter))})
        print(f"  {verfahren}: {parameter} -> AUC {zeilen[-1]['CV_AUC']:.4f}"
              + (f"  ({zeilen[-1]['Folds_nicht_konvergiert']} von 5 Folds nicht konvergiert)"
                 if zeilen[-1]["Folds_nicht_konvergiert"] else ""), flush=True)
raster = pd.DataFrame(zeilen)
raster.to_csv(aus / "c_parameterwahl.csv", sep=";", decimal=",", index=False)
print("\nBeste Parameter je Verfahren (höchste AUC):")
for verfahren, g in raster.groupby("Verfahren", sort=False):
    beste = g.sort_values("CV_AUC", ascending=False).iloc[0]
    print(f"  {verfahren}: {beste['Parameter']}  AUC {beste['CV_AUC']:.4f} "
          f"(Spanne im Raster {g['CV_AUC'].min():.4f} bis {g['CV_AUC'].max():.4f}) | "
          f"in modelle.py eingetragen: {'ja' if beste['in_modelle_py'] else 'NEIN'}")

# ------------------------------------------------------------------ 2 Resampling beim neuronalen Netz
print("\n=== 2) Neuronales Netz: Varianten des Klassenausgleichs (jeweils mit eigenem alpha) ===")
zeilen = [{"Variante": "ohne Ausgleich", "alpha": PARAMETER["Neuronales Netz"]["alpha"],
           "in_modelle_py": True, **bewerte(baue_modell("Neuronales Netz", False))}]
for variante in ("oversampling", "smote", "undersampling"):
    for alpha in (1.0, 3.0, 10.0, 30.0):
        zeilen.append({"Variante": variante, "alpha": alpha,
                       "in_modelle_py": variante == "oversampling"
                       and alpha == PARAMETER_AUSGLEICH["Neuronales Netz"]["alpha"],
                       **bewerte(baue_modell("Neuronales Netz", True, resampling=variante,
                                             parameter={"alpha": alpha}))})
        print(f"  {variante}, alpha {alpha}: AUC {zeilen[-1]['CV_AUC']:.4f}", flush=True)
resampling = pd.DataFrame(zeilen)
resampling.to_csv(aus / "c_resampling_nn.csv", sep=";", decimal=",", index=False)
print("\nBestes alpha je Variante (höchste AUC):")
print(resampling.sort_values("CV_AUC", ascending=False).groupby("Variante", sort=False).head(1)
      .round(4).to_string(index=False))

# ------------------------------------------------------------------ 3 Zufallsstartwerte
print("\n=== 3) Einfluss des Zufallsstartwerts (5 Startwerte) ===")
zeilen = []
for verfahren in ("Random Forest", "Neuronales Netz"):
    for ausgleich in (False, True):
        for seed in range(5):
            zeilen.append({"Verfahren": verfahren, "Ausgleich": "mit" if ausgleich else "ohne",
                           "Startwert": seed, **bewerte(baue_modell(verfahren, ausgleich, seed=seed))})
startwerte = pd.DataFrame(zeilen)
print(startwerte.groupby(["Verfahren", "Ausgleich"], sort=False)[["CV_AUC", "CV_F1"]]
      .agg(["min", "max"]).round(4).to_string())
startwerte.to_csv(aus / "c_startwerte.csv", sep=";", decimal=",", index=False)
