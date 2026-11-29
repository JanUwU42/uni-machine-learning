"""Abbildungen zu Teil II (Reinforcement Learning) für die Präsentation.

Liest die Lernkurven aus teil2_reinforcement/ergebnisse/ und zeichnet sie im Stil der übrigen
Abbildungen (hell oder Catppuccin Mocha, Auswahl über die Umgebungsvariable BETRUG_STIL).

Aufruf:  python praesentation/bilder_teil2.py <teil2_reinforcement/ergebnisse> <Zielordner>
"""
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "teil1_datamining" / "analyse"))
from stil import BLAU, GEDAEMPFT, ORANGE, TINTE, plt  # noqa: E402

quelle, ziel = Path(sys.argv[1]), Path(sys.argv[2])
ziel.mkdir(parents=True, exist_ok=True)
netz = pd.read_csv(quelle / "lernkurve_netz.csv", sep=";")
tabelle = pd.read_csv(quelle / "lernkurve_tabelle.csv", sep=";")


def beschriftung(partien: int) -> str:
    if partien >= 1_000_000:
        return f"{partien // 1_000_000} Mio."
    return f"{partien // 1000} Tsd." if partien else "0"


x = range(len(netz))
namen = [beschriftung(p) for p in netz["partien"]]


def achse(ax, titel, ylabel):
    ax.set_title(titel)
    ax.set_ylabel(ylabel)
    ax.set_xlabel("Trainingspartien gegen sich selbst")
    ax.set_xticks(list(x), namen, fontsize=8.5)
    ax.set_ylim(bottom=0)
    ax.legend(loc="upper right")


# Niederlagen gegen den Zufallsgegner
fig, ax = plt.subplots(figsize=(7.2, 3.6))
ax.plot(x, netz["o_niederlage"], color=ORANGE, marker="o", ms=4, label="Netz als O (zieht nach)")
ax.plot(x, netz["x_niederlage"], color=BLAU, marker="o", ms=4, label="Netz als X (beginnt)")
ax.plot(x, tabelle["o_niederlage"], color=ORANGE, ls="--", lw=1.3, alpha=0.75, label="Tabelle als O")
ax.plot(x, tabelle["x_niederlage"], color=BLAU, ls="--", lw=1.3, alpha=0.75, label="Tabelle als X")
achse(ax, "Verlorene Partien gegen einen Zufallsgegner", "Niederlagen in %")
fig.savefig(ziel / "rl_lernkurve.png", bbox_inches="tight", dpi=200)
plt.close(fig)

# Niederlagen gegen alle denkbaren Gegner
fig, ax = plt.subplots(figsize=(7.2, 3.6))
ax.plot(x, netz["verlustfolgen_mittel"], color=TINTE, marker="o", ms=4, label="Neuronales Netz")
ax.plot(x, tabelle["verlustfolgen_mittel"], color=GEDAEMPFT, ls="--", lw=1.5, label="Wertetabelle")
achse(ax, "Zugfolgen eines Gegners, gegen die der Spieler verliert", "Anzahl Zugfolgen")
fig.savefig(ziel / "rl_verlustfolgen.png", bbox_inches="tight", dpi=200)
plt.close(fig)
