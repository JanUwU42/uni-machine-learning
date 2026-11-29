"""Teilaufgabe c): Training mit drei Verfahren, 20 % Test-Holdout, Konfusionsmatrix,
Precision / Recall / Accuracy - erst als Basis, dann mit Verbesserungsmaßnahmen.

Stufen:
  1 Basis                     - Verfahren wie üblich, Schwellenwert 0,5
  2 Schwellenwert             - dasselbe Modell, Schwellenwert per Kreuzvalidierung auf den
                                Trainingsdaten gewählt (maximaler F1-Score)
  3 Ausgleich                 - Klassengewichte bzw. Oversampling, Schwellenwert 0,5
  4 Ausgleich + Schwellenwert - beide Maßnahmen zusammen

Zusätzlich als Vergleich das in der Vorlesung gezeigte Undersampling für alle drei Verfahren
(40 %, 20 %, 10 % der regulären Bestellungen bzw. 1:1), jeweils mit Schwellenwert 0,5 und mit
angepasstem Schwellenwert.

Aufruf:  python analyse/03_training.py <Trainingsdaten.csv> <ergebnisse/>
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import (average_precision_score, confusion_matrix, f1_score,
                             precision_recall_curve, roc_auc_score)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.tree import plot_tree

from features import ZIEL, lade_daten
from modelle import SEED, UNDERSAMPLING_ANTEILE, VERFAHREN, baue_beispielbaum, baue_modell
from stil import (BLAU, BLAU_SEQ, FLAECHE, GEDAEMPFT, ORANGE, TINTE2, VERFAHREN_FARBE, de, plt,
                  speichere, zellen_schrift)

train_pfad, aus = sys.argv[1], Path(sys.argv[2])
aus.mkdir(parents=True, exist_ok=True)
STUFEN = ["Basis", "Schwellenwert", "Ausgleich", "Ausgleich + Schwellenwert"]
SCHWELLEN = np.round(np.arange(0.01, 0.951, 0.01), 2)

d = lade_daten(train_pfad)
y = (d[ZIEL] == "ja").astype(int).to_numpy()
X = d.drop(columns=[ZIEL])

# 20 % der Trainingsdaten als Testdaten zurückhalten (stratifiziert: gleiche Betrugsquote)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.20, stratify=y, random_state=SEED)
print(f"Training: {len(y_tr)} Zeilen ({y_tr.sum()} Betrug) | Test: {len(y_te)} Zeilen ({y_te.sum()} Betrug)")
cv = StratifiedKFold(5, shuffle=True, random_state=SEED)


def kennzahlen(y_wahr, y_vorh):
    tn, fp, fn, tp = confusion_matrix(y_wahr, y_vorh, labels=[0, 1]).ravel()
    return {
        "TP": int(tp), "FP": int(fp), "FN": int(fn), "TN": int(tn),
        "Precision": tp / (tp + fp) if tp + fp else float("nan"),
        "Recall": tp / (tp + fn),
        "Accuracy": (tp + tn) / len(y_wahr),
        "F1": 2 * tp / (2 * tp + fp + fn) if tp else 0.0,
    }


def beste_schwelle(y_wahr, p):
    """Schwellenwert mit maximalem F1-Score (auf Out-of-Fold-Vorhersagen der Trainingsdaten)."""
    f1 = [f1_score(y_wahr, p >= s) for s in SCHWELLEN]
    return float(SCHWELLEN[int(np.argmax(f1))])


zeilen, test_p, cv_info, modelle = [], {}, [], {}
for verfahren in VERFAHREN:
    for ausgleich in (False, True):
        modell = baue_modell(verfahren, ausgleich)
        # Kreuzvalidierung nur auf dem Trainingsanteil -> Schwellenwert und Modellwahl ohne Blick auf die Testdaten
        p_oof = cross_val_predict(modell, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
        modell.fit(X_tr, y_tr)
        p_te = modell.predict_proba(X_te)[:, 1]
        modelle[(verfahren, ausgleich)] = modell
        schwelle = beste_schwelle(y_tr, p_oof)
        stufen = [(STUFEN[2], 0.5), (STUFEN[3], schwelle)] if ausgleich \
            else [(STUFEN[0], 0.5), (STUFEN[1], schwelle)]
        for stufe, s in stufen:
            test_p[(verfahren, stufe)] = (p_te, s)
            zeilen.append({"Verfahren": verfahren, "Stufe": stufe, "Schwellenwert": s,
                           **kennzahlen(y_te, p_te >= s),
                           "AUC_Test": roc_auc_score(y_te, p_te)})
            cv_info.append({"Verfahren": verfahren, "Stufe": stufe, "Ausgleich": ausgleich,
                            "Schwellenwert": s,
                            "CV_AUC": roc_auc_score(y_tr, p_oof),
                            "CV_AP": average_precision_score(y_tr, p_oof),
                            **{f"CV_{k}": v for k, v in kennzahlen(y_tr, p_oof >= s).items()
                               if k in ("Precision", "Recall", "Accuracy", "F1")}})
        print(f"fertig: {verfahren} (Ausgleich={ausgleich})", flush=True)

erg = pd.DataFrame(zeilen)
erg["Stufe"] = pd.Categorical(erg["Stufe"], STUFEN, ordered=True)
erg["Verfahren"] = pd.Categorical(erg["Verfahren"], VERFAHREN, ordered=True)
erg = erg.sort_values(["Stufe", "Verfahren"]).reset_index(drop=True)
cvt = pd.DataFrame(cv_info)
pd.set_option("display.width", 250)
print("\n=== Testergebnisse (6.000 zurückgehaltene Bestellungen) ===")
print(erg.round(4).to_string(index=False))
print("\n=== Kreuzvalidierung auf den 24.000 Trainingszeilen ===")
print(cvt.round(4).to_string(index=False))
erg.to_csv(aus / "c_testergebnisse.csv", sep=";", decimal=",", index=False)
cvt.to_csv(aus / "c_kreuzvalidierung.csv", sep=";", decimal=",", index=False)

# ------------------------------------------------------------------ Vergleich: Undersampling (Vorlesung, Kapitel 5.4)
# Parameter der Verfahren unverändert (neuronales Netz: alpha wie beim Oversampling).
print("\n=== Undersampling für alle drei Verfahren ===")
us = []
for verfahren in VERFAHREN:
    for anteil in UNDERSAMPLING_ANTEILE:
        modell = baue_modell(verfahren, False, undersampling=anteil)
        p_oof = cross_val_predict(modell, X_tr, y_tr, cv=cv, method="predict_proba")[:, 1]
        p_te = modell.fit(X_tr, y_tr).predict_proba(X_te)[:, 1]
        schwelle = beste_schwelle(y_tr, p_oof)
        name = "1:1" if anteil == "1:1" else f"{int(anteil * 100)} %"
        for art, s in (("0,5", 0.5), ("angepasst", schwelle)):
            us.append({"Verfahren": verfahren, "Regulaere_behalten": name, "Schwelle_Art": art,
                       "Schwellenwert": s, "CV_AUC": roc_auc_score(y_tr, p_oof),
                       "CV_F1": kennzahlen(y_tr, p_oof >= s)["F1"],
                       **kennzahlen(y_te, p_te >= s), "AUC_Test": roc_auc_score(y_te, p_te)})
    print(f"fertig: {verfahren} (Undersampling)", flush=True)
us = pd.DataFrame(us)
print(us.round(4).to_string(index=False))
us.to_csv(aus / "c_undersampling.csv", sep=";", decimal=",", index=False)
with open(aus / "c_undersampling.tex", "w", encoding="utf-8") as f:
    pz = lambda v: "--" if np.isnan(v) else de(v, 1, True).replace(" %", "\\,\\%")
    for verfahren in VERFAHREN:
        if verfahren != VERFAHREN[0]:
            f.write("\\midrule\n")
        for anteil in us["Regulaere_behalten"].unique():
            a = us[(us["Verfahren"] == verfahren) & (us["Regulaere_behalten"] == anteil)]
            fest, ang = a[a["Schwelle_Art"] == "0,5"].iloc[0], a[a["Schwelle_Art"] == "angepasst"].iloc[0]
            f.write(" & ".join([verfahren, anteil.replace(" %", "\\,\\%"), de(fest["CV_AUC"], 3),
                                pz(fest["Precision"]), pz(fest["Recall"]), de(fest["F1"], 3),
                                de(ang["Schwellenwert"], 2), pz(ang["Precision"]), pz(ang["Recall"]),
                                de(ang["F1"], 3), de(ang["CV_F1"], 3)]) + " \\\\\n")

# Referenz: triviales Modell "immer nein"
print(f"\nReferenz 'immer nein': Accuracy {1 - y_te.mean():.4f}, Recall 0, Precision nicht definiert")

# Auswahl für Teil d - nur anhand der Kreuzvalidierung auf den Trainingsdaten, nicht der Testdaten:
#   1. Kandidaten sind alle Varianten mit angepasstem Schwellenwert (Stufen 2 und 4 sowie die
#      Undersampling-Varianten).
#   2. Varianten, deren F1-Score höchstens TOLERANZ unter dem besten liegt, gelten als gleichwertig.
#      Die Toleranz entspricht der Schwankung, die allein ein anderer Zufallsstartwert auslöst
#      (siehe 02_parameterwahl.py, Abschnitt 3).
#   3. Unter den gleichwertigen entscheidet die schwellenwertunabhängige Trennschärfe (AUC).
TOLERANZ = 0.005
us_kand = us[us["Schwelle_Art"] == "angepasst"].assign(
    Stufe=lambda t: "Undersampling " + t["Regulaere_behalten"] + " + Schwellenwert", Ausgleich=False,
    Undersampling=lambda t: t["Regulaere_behalten"])
kandidaten = pd.concat([cvt[cvt["Stufe"].isin([STUFEN[1], STUFEN[3]])].assign(Undersampling=None),
                        us_kand[["Verfahren", "Stufe", "Ausgleich", "Undersampling", "Schwellenwert",
                                 "CV_AUC", "CV_F1"]]]
                       ).sort_values("CV_F1", ascending=False)
kandidaten = kandidaten.assign(gleichwertig=kandidaten["CV_F1"] >= kandidaten["CV_F1"].max() - TOLERANZ)
s3 = kandidaten[kandidaten["gleichwertig"]].sort_values("CV_AUC", ascending=False).iloc[0]
# "undersampling" ist None oder der behaltene Anteil regulärer Bestellungen (0.4, 0.2, 0.1, "1:1")
us_wahl = s3["Undersampling"]
if isinstance(us_wahl, str) and us_wahl.endswith("%"):
    us_wahl = float(us_wahl.rstrip(" %").replace(",", ".")) / 100
elif not isinstance(us_wahl, str):
    us_wahl = None
auswahl = {"verfahren": s3["Verfahren"], "ausgleich": bool(s3["Ausgleich"]), "undersampling": us_wahl,
           "stufe": s3["Stufe"],
           "schwellenwert_holdout": float(s3["Schwellenwert"]),
           "cv_f1": float(s3["CV_F1"]), "cv_auc": float(s3["CV_AUC"])}
(aus / "auswahl.json").write_text(json.dumps(auswahl, indent=2, ensure_ascii=False), encoding="utf-8")
print("\nRangfolge nach CV-F1:")
print(kandidaten[["Verfahren", "Stufe", "CV_F1", "CV_AUC", "gleichwertig"]].round(4).to_string(index=False))
kandidaten.to_csv(aus / "c_auswahl_kandidaten.csv", sep=";", decimal=",", index=False)
print("Auswahl für Teil d):", auswahl)

# ------------------------------------------------------------------ LaTeX-Tabelle
KURZ = dict(zip(STUFEN, ["1 Basis", "2 Schwelle", "3 Ausgleich", "4 Ausgl. + Schwelle"]))
with open(aus / "c_testergebnisse.tex", "w", encoding="utf-8") as f:
    letzte = None
    for _, r in erg.iterrows():
        if letzte is not None and r["Stufe"] != letzte:
            f.write("\\midrule\n")
        letzte = r["Stufe"]
        prec = "--" if np.isnan(r["Precision"]) else de(r["Precision"], 1, True).replace(" %", "\\,\\%")
        f.write(" & ".join([
            KURZ[str(r["Stufe"])], str(r["Verfahren"]), de(r["Schwellenwert"], 2),
            str(r["TP"]), str(r["FP"]), str(r["FN"]), str(r["TN"]), prec,
            de(r["Recall"], 1, True).replace(" %", "\\,\\%"),
            de(r["Accuracy"], 1, True).replace(" %", "\\,\\%"),
            de(r["F1"], 3)]) + " \\\\\n")


# ------------------------------------------------------------------ Konfusionsmatrizen
def zeichne_matrix(ax, r, titel):
    m = np.array([[r["TN"], r["FP"]], [r["FN"], r["TP"]]])
    anteil = m / m.sum(axis=1, keepdims=True)          # Einfärbung zeilenweise (je tatsächlicher Klasse)
    ax.imshow(anteil, cmap=BLAU_SEQ, vmin=0, vmax=1)
    namen = [["TN", "FP"], ["FN", "TP"]]
    for i in range(2):
        for j in range(2):
            farbe = zellen_schrift(anteil[i, j])
            ax.text(j, i - 0.08, de(m[i, j], 0), ha="center", va="center", fontsize=14,
                    fontweight="bold", color=farbe)
            ax.text(j, i + 0.24, namen[i][j], ha="center", va="center", fontsize=9.5, color=farbe)
    ax.set_xticks([0, 1], ["nein", "ja"])
    ax.set_yticks([0, 1], ["nein", "ja"])
    ax.set_xlabel("vorhergesagt")
    ax.set_ylabel("tatsächlich")
    ax.grid(False)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    prec = "–" if np.isnan(r["Precision"]) else de(r["Precision"], 1, True)
    ax.set_title(f"{titel}\nPrecision {prec} · Recall {de(r['Recall'], 1, True)}\n"
                 f"Accuracy {de(r['Accuracy'], 1, True)}", fontsize=10.5, fontweight="normal")


for nr, stufe in enumerate(STUFEN, start=1):
    fig, achsen = plt.subplots(1, 3, figsize=(10.5, 4.1))
    for ax, verfahren in zip(achsen, VERFAHREN):
        r = erg[(erg["Verfahren"] == verfahren) & (erg["Stufe"] == stufe)].iloc[0]
        extra = f" (Schwelle {de(r['Schwellenwert'], 2)})" if "Schwellenwert" in stufe else ""
        zeichne_matrix(ax, r, verfahren + extra)
    fig.suptitle(f"Konfusionsmatrizen auf den Testdaten – Stufe {nr}: {stufe}", x=0.01, ha="left",
                 fontweight="bold")
    fig.tight_layout()
    speichere(fig, aus, f"c_konfusion_{nr}")

# ------------------------------------------------------------------ Precision-Recall-Kurven
# Je Verfahren die Kurve ohne (durchgezogen) und mit Klassenausgleich (gestrichelt); Punkte =
# gewählte Schwellenwerte der Stufen 2 und 4.
fig, ax = plt.subplots(figsize=(6.4, 4.3))
for verfahren in VERFAHREN:
    for stufe, stil, marke in ((STUFEN[1], "-", "o"), (STUFEN[3], "--", "s")):
        p_te, schwelle = test_p[(verfahren, stufe)]
        prec, rec, _ = precision_recall_curve(y_te, p_te)
        ax.plot(rec * 100, prec * 100, stil, color=VERFAHREN_FARBE[verfahren], lw=1.6,
                label=verfahren if stil == "-" else None)
        r = erg[(erg["Verfahren"] == verfahren) & (erg["Stufe"] == stufe)].iloc[0]
        ax.plot(r["Recall"] * 100, r["Precision"] * 100, marke, ms=7, color=VERFAHREN_FARBE[verfahren],
                markeredgecolor=FLAECHE, markeredgewidth=1.5)
ax.plot([], [], "-", color=GEDAEMPFT, lw=1.6, label="ohne Ausgleich (Kreis: Stufe 2)")
ax.plot([], [], "--", color=GEDAEMPFT, lw=1.6, label="mit Ausgleich (Quadrat: Stufe 4)")
ax.axhline(y_te.mean() * 100, color=GEDAEMPFT, lw=1, ls=":")
ax.text(99, y_te.mean() * 100 - 3.2, "Zufall (Betrugsquote 5,8 %)", ha="right", fontsize=8, color=GEDAEMPFT)
ax.set_xlabel("Recall in % (Anteil der erkannten Betrugsfälle)")
ax.set_ylabel("Precision in %")
ax.set_ylim(0, 60)
ax.set_xlim(0, 100)
ax.set_title("Precision-Recall-Kurven auf den Testdaten")
ax.legend()
speichere(fig, aus, "c_precision_recall")

# ------------------------------------------------------------------ Welche Merkmale nutzen die Modelle?
# Random Forest: Permutationswichtigkeit wäre unverzerrter, die eingebaute Wichtigkeit genügt als
# grobe Orientierung. Logistische Regression: Koeffizienten der standardisierten Merkmale.
namen = modelle[("Random Forest", False)].named_steps["aufbereitung"].get_feature_names_out()
wichtig = pd.Series(modelle[("Random Forest", False)].named_steps["modell"].feature_importances_,
                    index=namen).sort_values()
koeff = pd.Series(modelle[("Logistische Regression", False)].named_steps["modell"].coef_[0],
                  index=namen)
pd.DataFrame({"RF_Wichtigkeit": wichtig, "LogReg_Koeffizient": koeff}).sort_values(
    "RF_Wichtigkeit", ascending=False).to_csv(aus / "c_merkmale.csv", sep=";", decimal=",")
fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.6))
top = koeff.reindex(koeff.abs().sort_values().index).tail(15)
a1.barh(top.index, top.values, color=[ORANGE if v > 0 else BLAU for v in top.values], height=0.65)
a1.axvline(0, color=GEDAEMPFT, lw=1)
a1.set_xlabel("Koeffizient (standardisiert): negativ senkt, positiv erhöht das Betrugsrisiko")
a1.set_title("Logistische Regression: 15 stärkste Merkmale")
top = wichtig.tail(15)
a2.barh(top.index, top.values * 100, color=ORANGE, height=0.65)
a2.set_xlabel("Anteil an der Gesamtwichtigkeit in %")
a2.set_title("Random Forest: 15 wichtigste Merkmale")
for ax in (a1, a2):
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)
fig.tight_layout()
speichere(fig, aus, "c_merkmale")

# ------------------------------------------------------------------ Beispielbaum (nur zur Veranschaulichung)
baum = baue_beispielbaum().fit(X_tr, y_tr)
fig, ax = plt.subplots(figsize=(12, 4.6))
plot_tree(baum.named_steps["modell"], max_depth=2, ax=ax, filled=True, rounded=True, fontsize=10,
          feature_names=list(baum.named_steps["aufbereitung"].get_feature_names_out()),
          class_names=["nein", "ja"], impurity=False, proportion=True, precision=2)
for knoten in ax.texts:                       # Pfeile und Kanten-Beschriftung an das Farbschema anpassen
    if knoten.arrow_patch is not None:
        knoten.arrow_patch.set_color(TINTE2)
    if knoten.get_bbox_patch() is None:
        knoten.set_color(TINTE2)
    else:
        knoten.set_color("#0b0b0b")
ax.set_title("Ein einzelner Entscheidungsbaum (mit Klassengewichten) – die obersten drei Ebenen")
ax.grid(False)
speichere(fig, aus, "c_beispielbaum")

# ------------------------------------------------------------------ Teil b: bringt die Artikel-Betrugsquote etwas?
print("\n=== Teil b) Zusatznutzen der Artikel-Betrugsquote (Target Encoding), 5-fache Kreuzvalidierung ===")
abl = []
for verfahren in VERFAHREN:
    for risiko in (False, True):
        p = cross_val_predict(baue_modell(verfahren, False, artikel_risiko=risiko), X_tr, y_tr,
                              cv=cv, method="predict_proba")[:, 1]
        abl.append({"Verfahren": verfahren, "Artikel-Betrugsquote": "mit" if risiko else "ohne",
                    "CV_AUC": roc_auc_score(y_tr, p), "CV_AP": average_precision_score(y_tr, p)})
abl = pd.DataFrame(abl)
print(abl.round(4).to_string(index=False))
abl.to_csv(aus / "b_artikel_risiko_vergleich.csv", sep=";", decimal=",", index=False)
