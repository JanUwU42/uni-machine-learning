"""Einheitlicher Diagrammstil für alle Abbildungen."""
import os
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

# Zwei Farbschemata: "hell" (Ausarbeitung) und "mocha" (Catppuccin Mocha, für die Präsentation).
# Auswahl über die Umgebungsvariable BETRUG_STIL.
SCHEMA = os.environ.get("BETRUG_STIL", "hell")
if SCHEMA == "mocha":
    BLAU = "#89b4fa"      # kein Betrug / neutrale Reihe
    ORANGE = "#fab387"    # Betrug (Peach)
    AQUA = "#a6e3a1"
    TINTE = "#cdd6f4"
    TINTE2 = "#bac2de"
    GEDAEMPFT = "#9399b2"
    GITTER = "#313244"
    ACHSE = "#585b70"
    FLAECHE = "#1e1e2e"
    KARTE = "#181825"
    _SEQ = ["#313244", "#45475a", "#5f78b0", "#89b4fa"]
    _HELLE_ZELLE_AB = 0.62     # ab diesem Anteil ist die Zelle hell -> dunkle Schrift
    _SCHRIFT_HELLE_ZELLE, _SCHRIFT_DUNKLE_ZELLE = "#11111b", TINTE
else:
    BLAU = "#2a78d6"
    ORANGE = "#eb6834"
    AQUA = "#1baf7a"
    TINTE = "#0b0b0b"
    TINTE2 = "#52514e"
    GEDAEMPFT = "#898781"
    GITTER = "#e1e0d9"
    ACHSE = "#c3c2b7"
    FLAECHE = "#fcfcfb"
    KARTE = "#ffffff"
    _SEQ = ["#eef4fd", "#cde2fb", "#86b6ef", "#3987e5", "#184f95"]
    _HELLE_ZELLE_AB = 2.0      # Zellen sind nie "hell" im Sinne von: dunkle Schrift erzwingen
    _SCHRIFT_HELLE_ZELLE, _SCHRIFT_DUNKLE_ZELLE = TINTE, "white"
BLAU_SEQ = LinearSegmentedColormap.from_list("blau", _SEQ)


def zellen_schrift(anteil: float) -> str:
    """Schriftfarbe für eine Zelle der Konfusionsmatrix (abhängig von deren Helligkeit)."""
    if SCHEMA == "mocha":
        return _SCHRIFT_HELLE_ZELLE if anteil > _HELLE_ZELLE_AB else _SCHRIFT_DUNKLE_ZELLE
    return _SCHRIFT_DUNKLE_ZELLE if anteil > 0.6 else TINTE


VERFAHREN_FARBE = {"Logistische Regression": BLAU, "Random Forest": ORANGE, "Neuronales Netz": AQUA}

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
    "axes.titlecolor": TINTE,
    "legend.labelcolor": TINTE2,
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
