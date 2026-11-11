"""Teilaufgaben a) und b): Analyse des Zielattributs und der Spalten ANUMMER_01..10.

Aufruf:  python analyse/01_exploration.py <Trainingsdaten.csv> <Klassifizierungsdaten.csv> <ergebnisse/>
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from features import ANUMMER, SCHLUESSEL, WOCHENTAGE, ZIEL, artikel_lang, artikel_liste, lade_daten
from stil import BLAU, GEDAEMPFT, ORANGE, TINTE2, de, plt, speichere

train_pfad, klass_pfad, aus = sys.argv[1], sys.argv[2], Path(sys.argv[3])
aus.mkdir(parents=True, exist_ok=True)
d = lade_daten(train_pfad)
k = lade_daten(klass_pfad)
y = (d[ZIEL] == "ja").astype(int)
quote = y.mean()
protokoll = []


def log(*teile):
    text = " ".join(str(t) for t in teile)
    print(text)
    protokoll.append(text)


# ---------------------------------------------------------------- Teil a
log("=== Teil a) Zielattribut TARGET_BETRUG ===")
log(f"Trainingsdaten: {len(d)} Zeilen, {d.shape[1]} Spalten | Klassifizierungsdaten: {len(k)} Zeilen")
anz = d[ZIEL].value_counts()
log(f"nein: {anz['nein']} ({anz['nein'] / len(d):.2%}) | ja: {anz['ja']} ({anz['ja'] / len(d):.2%})")
log(f"Verhältnis nein:ja = {anz['nein'] / anz['ja']:.1f} : 1")
log(f"Accuracy eines Modells, das immer 'nein' sagt: {anz['nein'] / len(d):.2%}")
log(f"Doppelte BESTELLIDENT: {d[SCHLUESSEL].duplicated().sum()}")

fig, ax = plt.subplots(figsize=(5.2, 3.2))
balken = ax.bar(["nein (bezahlt)", "ja (Betrug)"], [anz["nein"], anz["ja"]],
                color=[BLAU, ORANGE], width=0.55)
for b, n in zip(balken, [anz["nein"], anz["ja"]]):
    ax.text(b.get_x() + b.get_width() / 2, n + 400, f"{de(n, 0)}\n({de(n / len(d), 1, True)})",
            ha="center", va="bottom", fontsize=10)
ax.set_ylim(0, 34000)
ax.set_ylabel("Anzahl Bestellungen")
ax.set_title("Verteilung des Zielattributs TARGET_BETRUG (Trainingsdaten)")
ax.yaxis.set_major_formatter(lambda v, _: de(v, 0))
speichere(fig, aus, "a_klassenverteilung")

# Betrugsquote nach einzelnen Merkmalen
stunde = pd.to_datetime(d["TIME_BEST"]).dt.hour
gruppen = {
    "Zahlungsmethode": d["Z_METHODE"],
    "Neukunde": d["NEUKUNDE"],
    "Wochentag": pd.Categorical(d["TAG_BEST"], WOCHENTAGE, ordered=True),
    "Uhrzeit (Stunde)": stunde,
    "E-Mail angegeben": d["B_EMAIL"],
    "Aktuelle Mahnstufe": d["MAHN_AKT"],
}
fig, achsen = plt.subplots(2, 3, figsize=(12, 5.8))
tabellen = []
for ax, (titel, spalte) in zip(achsen.ravel(), gruppen.items()):
    t = y.groupby(spalte, observed=True).agg(["mean", "size"])
    tabellen.append(t.assign(Merkmal=titel).reset_index(names="Wert"))
    log(f"\nBetrugsquote nach {titel}:")
    log(t.rename(columns={"mean": "Betrugsquote", "size": "Anzahl"}).round(4).to_string())
    x = [str(i) for i in t.index]
    ax.bar(x, t["mean"] * 100, color=ORANGE, width=0.7)
    ax.axhline(quote * 100, color=GEDAEMPFT, lw=1, ls="--")
    ax.set_title(titel, pad=10)
    ax.set_ylabel("Betrugsquote in %")
    ax.set_ylim(0, t["mean"].max() * 118)
    ax.tick_params(axis="x", labelsize=8.5)
    if len(x) > 8:
        ax.set_xticks(range(0, len(x), 3))
    else:
        for i, v in enumerate(t["mean"] * 100):
            ax.text(i, v + 0.2, de(v, 1), ha="center", va="bottom", fontsize=8.5, color=TINTE2)
fig.suptitle("Betrugsquote nach ausgewählten Merkmalen (gestrichelt: Durchschnitt)",
             x=0.01, ha="left", fontweight="bold")
fig.tight_layout()
speichere(fig, aus, "a_betrugsquote_merkmale")
pd.concat(tabellen).to_csv(aus / "a_betrugsquoten.csv", sep=";", decimal=",", index=False)

# Prüfkennzeichen
log("\nBetrugsquote, wenn Prüfkennzeichen = ja:")
for s in ["CHK_LADR", "CHK_RADR", "CHK_KTO", "CHK_CARD", "CHK_COOKIE", "CHK_IP"]:
    m = d[s] == "ja"
    log(f"  {s}: {y[m].mean():.2%} bei {m.sum()} Bestellungen")

# Platzhalter / fehlende Werte
log("\nPlatzhalter und fehlende Werte:")
log(f"  B_GEBDATUM = 1899-12-30 (nicht angegeben): {d['B_GEBDATUM'].str.startswith('1899').mean():.2%}")
log(f"  DATUM_LBEST = 1899-12-30 (keine Vorbestellung): {d['DATUM_LBEST'].str.startswith('1899').mean():.2%}")
log(f"  Z_CARD_ART leer: {(d['Z_CARD_ART'] == '').mean():.2%} | Z_LAST_NAME leer: {(d['Z_LAST_NAME'] == '').mean():.2%}")

# ---------------------------------------------------------------- Teil b
log("\n=== Teil b) ANUMMER_01 bis ANUMMER_10 ===")
belegt = (d[ANUMMER] != "NULL").mean()
for s in ANUMMER:
    log(f"  {s}: {belegt[s]:.2%} belegt, {d[s].nunique() - (d[s] == 'NULL').any()} verschiedene Artikel")
artikel = artikel_liste(d)
log(f"Anzahl belegter ANUMMER-Spalten == ANZ_BEST in {(artikel.str.len() == d['ANZ_BEST'].astype(int)).mean():.2%} der Zeilen")
log(f"Anteil NULL-Zellen in den 10 Spalten: {(d[ANUMMER] == 'NULL').to_numpy().mean():.2%}")
lang = artikel_lang(d)
lang["y"] = lang[SCHLUESSEL].map(dict(zip(d[SCHLUESSEL], y)))
log(f"Lange Form: {len(lang)} Zeilen (Bestellung, Artikel), {lang['ARTIKELNUMMER'].nunique()} verschiedene Artikel")
roh = pd.concat([d[s] for s in ANUMMER])
log(f"7-stellige Nummern mit führender Null: {(roh.str.len() == 7).sum()}")
je_artikel = lang.groupby("ARTIKELNUMMER")["y"].agg(["mean", "size"])
log(f"Bestellungen je Artikel: Median {je_artikel['size'].median():.0f}, min {je_artikel['size'].min()}, max {je_artikel['size'].max()}")
gleicher = pd.Series([a in set(l[:i]) for l in artikel for i, a in enumerate(l)]).sum()
log(f"Mehrfach in derselben Bestellung genannte Artikel: {gleicher}")
k_artikel = set(artikel_lang(k)["ARTIKELNUMMER"])
log(f"Artikel in Klassifizierungsdaten: {len(k_artikel)}, davon nicht in Trainingsdaten: {len(k_artikel - set(lang['ARTIKELNUMMER']))}")
wg = lang.groupby(lang["ARTIKELNUMMER"].str[0])["y"].agg(["mean", "size"])
log("Betrugsquote nach erster Ziffer der Artikelnummer (Warengruppe):")
log(wg.round(4).to_string())
lang.drop(columns="y").head(2000).to_csv(aus / "b_artikel_lang_auszug.csv", sep=";", index=False)

fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.3))
a1.bar([s[-2:] for s in ANUMMER], belegt * 100, color=BLAU, width=0.7)
for i, v in enumerate(belegt * 100):
    a1.text(i, v + 1.5, de(v, 1 if v < 10 else 0), ha="center", fontsize=8.5, color=TINTE2)
a1.set_title("Anteil belegter Zellen je Spalte ANUMMER_xx")
a1.set_ylabel("belegt in %")
a1.set_xlabel("Spalte ANUMMER_…")
a2.bar(wg.index, wg["mean"] * 100, color=ORANGE, width=0.7)
a2.axhline(lang["y"].mean() * 100, color=GEDAEMPFT, lw=1, ls="--")
for i, v in enumerate(wg["mean"] * 100):
    a2.text(i, v + 0.15, de(v, 1), ha="center", fontsize=8.5, color=TINTE2)
a2.set_title("Betrugsquote nach 1. Ziffer der Artikelnummer")
a2.set_ylabel("Betrugsquote in %")
a2.set_xlabel("erste Ziffer (vermutete Warengruppe)")
fig.tight_layout()
speichere(fig, aus, "b_artikelnummern")

(aus / "protokoll_01_exploration.txt").write_text("\n".join(protokoll), encoding="utf-8")
