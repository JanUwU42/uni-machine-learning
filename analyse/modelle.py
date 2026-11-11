"""Die drei Verfahren - jeweils als Basisvariante und mit Ausgleich des Klassenungleichgewichts."""
from imblearn.over_sampling import RandomOverSampler
from imblearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from features import Aufbereitung

SEED = 42
VERFAHREN = ["Entscheidungsbaum", "Random Forest", "Neuronales Netz"]


def baue_modell(verfahren: str, ausgleich: bool, artikel_risiko: bool = False) -> Pipeline:
    """Vollständige Pipeline: Rohdaten -> Merkmale -> (Skalierung/Oversampling) -> Klassifikator.

    ausgleich=True:
      * Entscheidungsbaum / Random Forest: Klassengewichte (class_weight="balanced"),
        d. h. ein Betrugsfall zählt beim Training ca. 16-mal so viel wie ein Normalfall.
      * Neuronales Netz: zufälliges Oversampling der Betrugsfälle (nur im Trainingsanteil),
        da der MLP keine Klassengewichte unterstützt.
    """
    schritte = [("aufbereitung", Aufbereitung(artikel_risiko=artikel_risiko))]
    if verfahren == "Entscheidungsbaum":
        schritte.append(("modell", DecisionTreeClassifier(
            max_depth=6, min_samples_leaf=50,
            class_weight="balanced" if ausgleich else None, random_state=SEED)))
    elif verfahren == "Random Forest":
        schritte.append(("modell", RandomForestClassifier(
            n_estimators=300, min_samples_leaf=20, n_jobs=-1,
            class_weight="balanced_subsample" if ausgleich else None, random_state=SEED)))
    elif verfahren == "Neuronales Netz":
        schritte.append(("skalierung", StandardScaler()))
        if ausgleich:
            schritte.append(("oversampling", RandomOverSampler(random_state=SEED)))
        schritte.append(("modell", MLPClassifier(
            hidden_layer_sizes=(16,), activation="relu", alpha=3.0,
            max_iter=60, random_state=SEED)))
    else:
        raise ValueError(verfahren)
    return Pipeline(schritte)
