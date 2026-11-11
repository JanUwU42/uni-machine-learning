"""Einheitlicher Diagrammstil für alle Abbildungen."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLAU = "#2a78d6"      # kein Betrug / neutrale Reihe
ORANGE = "#eb6834"    # Betrug
AQUA = "#1baf7a"
TINTE = "#0b0b0b"
TINTE2 = "#52514e"
GEDAEMPFT = "#898781"
GITTER = "#e1e0d9"
ACHSE = "#c3c2b7"
FLAECHE = "#fcfcfb"
BLAU_SEQ = LinearSegmentedColormap.from_list(
    "blau", ["#eef4fd", "#cde2fb", "#86b6ef", "#3987e5", "#184f95"])
VERFAHREN_FARBE = {"Entscheidungsbaum": BLAU, "Random Forest": ORANGE, "Neuronales Netz": AQUA}

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"],
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.titlelocation": "left",
    "axes.labelcolor": TINTE2,
    "axes.edgecolor": ACHSE,
    "axes.facecolor": FLAECHE,
    "figure.facecolor": FLAECHE,
    "savefig.facecolor": FLAECHE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "axes.grid.axis": "y",
    "axes.axisbelow": True,
    "grid.color": GITTER,
    "grid.linewidth": 0.8,
    "xtick.color": GEDAEMPFT,
    "ytick.color": GEDAEMPFT,
    "xtick.labelcolor": TINTE2,
    "ytick.labelcolor": TINTE2,
    "text.color": TINTE,
    "legend.frameon": False,
    "lines.linewidth": 2,
})


def speichere(fig, ordner: Path, name: str):
    """Speichert als PDF (Ausarbeitung) und PNG (Präsentation)."""
    ordner.mkdir(parents=True, exist_ok=True)
    fig.savefig(ordner / f"{name}.pdf", bbox_inches="tight")
    fig.savefig(ordner / f"{name}.png", bbox_inches="tight", dpi=200)
    plt.close(fig)


def de(zahl, stellen=1, prozent=False):
    """Zahl mit deutschem Dezimalkomma formatieren."""
    if prozent:
        return f"{zahl * 100:.{stellen}f}".replace(".", ",") + " %"
    if stellen == 0:
        return f"{zahl:,.0f}".replace(",", ".")
    return f"{zahl:.{stellen}f}".replace(".", ",")
