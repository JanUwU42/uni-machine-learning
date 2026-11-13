"""Prozessdiagramm für Teil d) (Ablauf der Vorhersage).

Aufruf:  python analyse/05_prozessdiagramm.py <ergebnisse/>
"""
import json
import sys
from pathlib import Path

from matplotlib.patches import FancyBboxPatch

from stil import KARTE, BLAU, GEDAEMPFT, ORANGE, TINTE, TINTE2, de, plt, speichere

aus = Path(sys.argv[1])
info = json.loads((aus / "d_vorhersage_info.json").read_text(encoding="utf-8"))

fig, ax = plt.subplots(figsize=(12, 4.6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 4.6)
ax.axis("off")


def kasten(x, y, titel, text, farbe=BLAU, b=2.1, h=1.15):
    ax.add_patch(FancyBboxPatch((x, y), b, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=KARTE, ec=farbe, lw=1.8))
    ax.text(x + b / 2, y + h - 0.27, titel, ha="center", va="center", fontsize=9.5,
            fontweight="bold", color=TINTE)
    ax.text(x + b / 2, y + h / 2 - 0.2, text, ha="center", va="center", fontsize=8, color=TINTE2)
    return x, y, b, h


def pfeil(a, b_):
    ax.annotate("", xy=b_, xytext=a, arrowprops=dict(arrowstyle="-|>", color=GEDAEMPFT, lw=1.5))


oben, unten = 3.0, 0.6
k1 = kasten(0.1, oben, "Trainingsdaten", "30.000 Bestellungen\nmit TARGET_BETRUG")
k2 = kasten(2.6, oben, "Aufbereitung", "ja/nein als 0/1, Alter, Uhrzeit,\nWarenkorb aus ANUMMER_xx")
DETAILS = {"Random Forest": "300 Bäume", "Neuronales Netz": "1 verdeckte Schicht",
           "Logistische Regression": "standardisierte Merkmale"}
k3 = kasten(5.1, oben, info["verfahren"], DETAILS[info["verfahren"]] + ",\n"
            + ("mit Klassenausgleich" if info["ausgleich"] else "ohne Klassengewichte"), ORANGE)
k4 = kasten(7.6, oben, "Schwellenwert", f"5-fache Kreuzvalidierung\nergibt Schwelle {de(info['schwellenwert'], 2)}", ORANGE)
n1 = kasten(0.1, unten, "Klassifizierungsdaten", "20.000 Bestellungen\nohne Zielattribut")
n2 = kasten(2.6, unten, "Aufbereitung", "identische Schritte\nwie beim Training")
n3 = kasten(5.1, unten, "Trainiertes Modell", "Betrugswahrscheinlichkeit\nje Bestellung (Score)", ORANGE)
n4 = kasten(7.6, unten, "Entscheidung", f"Score ≥ {de(info['schwellenwert'], 2)} = „ja“\nsonst „nein“", ORANGE)
n5 = kasten(10.0, unten, "Ergebnisdatei", f"{de(info['anzahl_ja'], 0)} × ja\n{de(info['anzahl_gesamt'] - info['anzahl_ja'], 0)} × nein", b=1.9)

for a, b_ in [(k1, k2), (k2, k3), (k3, k4), (n1, n2), (n2, n3), (n3, n4), (n4, n5)]:
    pfeil((a[0] + a[2] + 0.03, a[1] + a[3] / 2), (b_[0] - 0.03, b_[1] + b_[3] / 2))
pfeil((k3[0] + k3[2] / 2, k3[1] - 0.03), (n3[0] + n3[2] / 2, n3[1] + n3[3] + 0.03))
pfeil((k4[0] + k4[2] / 2, k4[1] - 0.03), (n4[0] + n4[2] / 2, n4[1] + n4[3] + 0.03))
ax.text(0.1, 4.4, "Training (mit Verbesserungsmaßnahme aus Teil c: angepasster Schwellenwert)", fontsize=10, fontweight="bold")
ax.text(0.1, 2.0, "Anwendung auf neue Bestellungen", fontsize=10, fontweight="bold")
speichere(fig, aus, "d_prozess")
