"""Teilaufgabe d): Vorhersage von TARGET_BETRUG für die Klassifizierungsdaten.

Die in Teil c) gewählte Variante wird - inklusive Verbesserungsmaßnahme (angepasster
Schwellenwert, je nach Auswahl zusätzlich Ausgleich der Klassen) - auf ALLEN 30.000
Trainingsdaten neu trainiert und auf die 20.000 neuen Bestellungen angewendet.

Aufruf:  python analyse/04_vorhersage.py <Trainingsdaten.csv> <Klassifizierungsdaten.csv> <ergebnisse/>
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, cross_val_predict

from features import SCHLUESSEL, ZIEL, lade_daten
from modelle import SEED, baue_modell
from stil import BLAU, GEDAEMPFT, ORANGE, de, plt, speichere

train_pfad, klass_pfad, aus = sys.argv[1], sys.argv[2], Path(sys.argv[3])

# 1) Daten laden
train = lade_daten(train_pfad)
neu = lade_daten(klass_pfad)
y = (train[ZIEL] == "ja").astype(int).to_numpy()
X = train.drop(columns=[ZIEL])
assert list(X.columns) == list(neu.columns), "Spalten der beiden Dateien passen nicht zusammen"
print(f"1) Geladen: {len(train)} Trainingsdaten ({y.sum()} Betrug), {len(neu)} Klassifizierungsdaten")

# 2) Gewähltes Verfahren aus Teil c)
auswahl = json.loads((aus / "auswahl.json").read_text(encoding="utf-8"))
verfahren, ausgleich = auswahl["verfahren"], auswahl["ausgleich"]
modell = baue_modell(verfahren, ausgleich=ausgleich, undersampling=auswahl.get("undersampling"))
print(f"2) Verfahren: {verfahren} {'mit' if ausgleich else 'ohne'} Klassenausgleich, "
      "Schwellenwert wird angepasst")
print("   Pipeline:", " -> ".join(name for name, _ in modell.steps))

# 3) Schwellenwert per 5-facher Kreuzvalidierung auf allen Trainingsdaten bestimmen
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
p_oof = cross_val_predict(modell, X, y, cv=cv, method="predict_proba")[:, 1]
kandidaten = np.round(np.arange(0.01, 0.951, 0.01), 2)
f1 = [f1_score(y, p_oof >= s) for s in kandidaten]
schwelle = float(kandidaten[int(np.argmax(f1))])
print(f"3) Schwellenwert (max. F1 in der Kreuzvalidierung): {schwelle:.2f} (F1 = {max(f1):.3f})")

# 4) Endgültiges Training auf allen 30.000 Trainingsdaten
modell.fit(X, y)
print("4) Modell auf allen Trainingsdaten trainiert")

# 5) Vorhersage für die neuen Bestellungen
p_neu = modell.predict_proba(neu)[:, 1]
vorhersage = pd.DataFrame({
    SCHLUESSEL: neu[SCHLUESSEL],
    ZIEL: np.where(p_neu >= schwelle, "ja", "nein"),
    # abgerundet statt gerundet, damit Score und Entscheidung in der Datei zusammenpassen
    "BETRUG_SCORE": np.floor(p_neu * 1e4 + 1e-9) / 1e4,
})
assert ((vorhersage["BETRUG_SCORE"] >= schwelle) == (vorhersage[ZIEL] == "ja")).all()
ziel_datei = aus / "Klassifizierungsdaten_Vorhersage.csv"
vorhersage.to_csv(ziel_datei, sep=";", decimal=",", index=False, encoding="utf-8-sig")
voll = neu.copy()
voll.insert(1, ZIEL, vorhersage[ZIEL])
voll.to_csv(aus / "Klassifizierungsdaten_mit_Vorhersage.csv", sep=";", index=False, encoding="utf-8-sig")
n_ja = int((vorhersage[ZIEL] == "ja").sum())
print(f"5) Vorhersage gespeichert: {ziel_datei.name}")
print(f"   ja: {n_ja} ({n_ja / len(neu):.2%}) | nein: {len(neu) - n_ja} ({1 - n_ja / len(neu):.2%})")
print(f"   Zum Vergleich: In der Kreuzvalidierung wurden {np.mean(p_oof >= schwelle):.2%} als 'ja' markiert,")
print(f"   tatsächliche Betrugsquote der Trainingsdaten: {y.mean():.2%}")
print("\nErste Zeilen der Ergebnisdatei:")
print(vorhersage.head(10).to_string(index=False))

json.dump({"verfahren": verfahren, "ausgleich": ausgleich, "schwellenwert": schwelle, "cv_f1": float(max(f1)),
           "anzahl_ja": n_ja, "anzahl_gesamt": len(neu), "anteil_ja": n_ja / len(neu),
           "cv_anteil_ja": float(np.mean(p_oof >= schwelle))},
          open(aus / "d_vorhersage_info.json", "w", encoding="utf-8"), indent=2, ensure_ascii=False)

# Abbildung: Verteilung der Betrugs-Scores in den neuen Daten
fig, ax = plt.subplots(figsize=(6.5, 3.6))
kanten = np.arange(0, p_neu.max() + 0.02, 0.01)
ax.hist(p_neu[p_neu < schwelle], bins=kanten, color=BLAU, label="Vorhersage nein", rwidth=0.9)
ax.hist(p_neu[p_neu >= schwelle], bins=kanten, color=ORANGE, label="Vorhersage ja (Betrug)", rwidth=0.9)
ax.axvline(schwelle, color=GEDAEMPFT, lw=1, ls="--")
ax.text(schwelle + 0.004, ax.get_ylim()[1] * 0.92, f"Schwellenwert {de(schwelle, 2)}", fontsize=8.5,
        color=GEDAEMPFT)
ax.set_xlabel("Vom Modell geschätzte Betrugswahrscheinlichkeit (Score)")
ax.set_ylabel("Anzahl Bestellungen")
ax.set_title(f"Klassifizierungsdaten: Verteilung der Scores ({verfahren})")
ax.yaxis.set_major_formatter(lambda v, _: de(v, 0))
ax.xaxis.set_major_formatter(lambda v, _: de(v, 2))
ax.set_xlim(0, kanten[-1])
ax.legend()
speichere(fig, aus, "d_score_verteilung")
