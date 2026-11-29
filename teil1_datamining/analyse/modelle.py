"""Die drei Verfahren - jeweils als Basisvariante und mit Ausgleich des Klassenungleichgewichts.

Die Parameter in PARAMETER und PARAMETER_AUSGLEICH wurden in 02_parameterwahl.py per 5-facher Kreuzvalidierung auf dem
Trainingsanteil gewählt (höchste AUC je Verfahren).
"""
from imblearn.over_sampling import SMOTE, RandomOverSampler
from imblearn.pipeline import Pipeline
from imblearn.under_sampling import RandomUnderSampler
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from features import Aufbereitung

SEED = 42
VERFAHREN = ["Logistische Regression", "Random Forest", "Neuronales Netz"]

PARAMETER = {
    "Logistische Regression": {"C": 10.0},
    "Random Forest": {"min_samples_leaf": 20, "max_features": "sqrt"},
    "Neuronales Netz": {"hidden_layer_sizes": (16,), "alpha": 1.0},
}
# Mit Resampling sieht das neuronale Netz jeden Betrugsfall vielfach und braucht eine stärkere
# Regularisierung; alpha wurde dafür getrennt gewählt (02_parameterwahl.py, Abschnitt 2).
PARAMETER_AUSGLEICH = {"Neuronales Netz": {"alpha": 10.0}}
RESAMPLER = {"oversampling": RandomOverSampler, "smote": SMOTE, "undersampling": RandomUnderSampler}
# Undersampling wie in der Vorlesung (Kapitel 5.4): Anteil der regulären Bestellungen, der im
# Training bleibt. "1:1" reduziert sie auf die Zahl der Betrugsfälle.
UNDERSAMPLING_ANTEILE = [0.4, 0.2, 0.1, "1:1"]


class BehalteAnteil:
    """Sampling-Strategie für RandomUnderSampler: behält alle Betrugsfälle (Klasse 1) und nur den
    angegebenen Anteil der regulären Bestellungen (Klasse 0)."""

    def __init__(self, anteil: float):
        self.anteil = anteil

    def __call__(self, y):
        return {0: int(round(self.anteil * int((y == 0).sum())))}


def baue_modell(verfahren: str, ausgleich: bool, artikel_risiko: bool = False,
                parameter: dict | None = None, resampling: str = "oversampling",
                seed: int = SEED, undersampling: float | str | None = None) -> Pipeline:
    """Vollständige Pipeline: Rohdaten -> Merkmale -> (Skalierung/Resampling) -> Klassifikator.

    ausgleich=True:
      * Logistische Regression / Random Forest: Klassengewichte (class_weight="balanced"),
        d. h. ein Betrugsfall zählt beim Training ca. 16-mal so viel wie ein Normalfall.
      * Neuronales Netz: Resampling nur im Trainingsanteil (Standard: zufälliges Oversampling
        der Betrugsfälle), da der MLP in scikit-learn keine Klassengewichte unterstützt.
    parameter überschreibt einzelne Werte aus PARAMETER (für die Parameterwahl).
    undersampling (0.4, 0.2, 0.1 oder "1:1"): Vergleichsvariante nach der Vorlesung für alle drei
      Verfahren. Im Trainingsanteil bleibt nur dieser Anteil der regulären Bestellungen; es gibt
      dann keine Klassengewichte und kein Oversampling (ausgleich muss False sein). Das neuronale
      Netz verwendet dabei die stärkere Regularisierung aus PARAMETER_AUSGLEICH.
    """
    if undersampling is not None and ausgleich:
        raise ValueError("undersampling und ausgleich schließen sich aus")
    resample = ausgleich or undersampling is not None
    p = {**PARAMETER[verfahren], **(PARAMETER_AUSGLEICH.get(verfahren, {}) if resample else {}),
         **(parameter or {})}
    schritte = [("aufbereitung", Aufbereitung(artikel_risiko=artikel_risiko))]

    def reduziere():
        if undersampling is not None:
            strategie = "auto" if undersampling == "1:1" else BehalteAnteil(float(undersampling))
            schritte.append(("undersampling", RandomUnderSampler(sampling_strategy=strategie,
                                                                 random_state=seed)))

    if verfahren == "Logistische Regression":
        schritte.append(("skalierung", StandardScaler()))
        reduziere()
        schritte.append(("modell", LogisticRegression(
            max_iter=2000, class_weight="balanced" if ausgleich else None, **p)))
    elif verfahren == "Random Forest":
        reduziere()
        schritte.append(("modell", RandomForestClassifier(
            n_estimators=300, n_jobs=-1, random_state=seed,
            class_weight="balanced_subsample" if ausgleich else None, **p)))
    elif verfahren == "Neuronales Netz":
        schritte.append(("skalierung", StandardScaler()))
        reduziere()
        if ausgleich:
            schritte.append(("resampling", RESAMPLER[resampling](random_state=seed)))
        # Training bis zur Konvergenz (Trainingsfehler verbessert sich 10 Epochen lang nicht mehr).
        # Bewusst ohne early_stopping: dessen Kriterium ist die Accuracy einer Validierungsmenge,
        # und die liegt hier unabhängig vom Modell bei rund 94 % (siehe Teil a).
        # Gegen Overfitting wirkt stattdessen die L2-Regularisierung (alpha).
        schritte.append(("modell", MLPClassifier(
            activation="relu", max_iter=300, random_state=seed, **p)))
    else:
        raise ValueError(verfahren)
    return Pipeline(schritte)


def baue_beispielbaum() -> Pipeline:
    """Ein einzelner flacher Entscheidungsbaum - nur zur Veranschaulichung, wie ein Baum des
    Random Forest die Bestellungen aufteilt. Er gehört nicht zu den drei verglichenen Verfahren."""
    return Pipeline([("aufbereitung", Aufbereitung(artikel_risiko=False)),
                     ("modell", DecisionTreeClassifier(max_depth=3, min_samples_leaf=200,
                                                       class_weight="balanced", random_state=SEED))])
