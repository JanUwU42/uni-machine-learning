"""Gemeinsame Datenaufbereitung für die Betrugserkennung (Data-Mining-Aufgabe).

Enthält:
  * lade_daten()        - CSV einlesen (Semikolon, Dezimalkomma, "NULL")
  * artikel_liste()     - ANUMMER_01..10 in eine Liste je Bestellung umformen (Teil b)
  * basis_merkmale()    - alle zeilenweise berechenbaren Merkmale (ohne Lernen)
  * ArtikelRisiko       - Betrugsquote je Artikel, wird NUR auf Trainingsdaten gelernt
  * Aufbereitung        - sklearn-Transformer, der beides kombiniert
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.model_selection import StratifiedKFold

ZIEL = "TARGET_BETRUG"
SCHLUESSEL = "BESTELLIDENT"
ANUMMER = [f"ANUMMER_{i:02d}" for i in range(1, 11)]
JA_NEIN = [
    "B_EMAIL", "B_TELEFON", "FLAG_LRIDENTISCH", "FLAG_NEWSLETTER", "NEUKUNDE",
    "CHK_LADR", "CHK_RADR", "CHK_KTO", "CHK_CARD", "CHK_COOKIE", "CHK_IP",
    "FAIL_LPLZ", "FAIL_LORT", "FAIL_LPLZORTMATCH",
    "FAIL_RPLZ", "FAIL_RORT", "FAIL_RPLZORTMATCH",
]
WOCHENTAGE = ["Mo", "Di", "Mi", "Do", "Fr", "Sa", "So"]
ZAHLMETHODEN = ["Rechnung", "Kreditkarte", "Lastschrift", "Kundenkarte"]
KARTENARTEN = ["Eurocard", "Visa", "Amex", "Kundenkarte"]
WARENGRUPPEN = ["1", "2", "3", "4", "5", "6"]
PLATZHALTER_DATUM = "1899-12-30"
# Die Daten stammen aus 2005; jüngste "letzte Bestellung" liegt Anfang 2005.
STICHTAG = pd.Timestamp("2005-03-01")


def lade_daten(pfad) -> pd.DataFrame:
    """Liest eine der beiden CSV-Dateien unverändert als Text ein."""
    return pd.read_csv(pfad, sep=";", encoding="utf-8-sig", dtype=str,
                       keep_default_na=False)


def _zahl(spalte: pd.Series) -> pd.Series:
    return pd.to_numeric(spalte.str.replace(",", ".", regex=False), errors="coerce")


def artikel_liste(df: pd.DataFrame) -> pd.Series:
    """Teil b: aus 10 Spalten wird eine Liste der bestellten Artikel je Bestellung.

    Einige Nummern sind 7-stellig mit führender Null ("0609500") - sie werden auf
    das 6-stellige Format normalisiert.
    """
    werte = df[ANUMMER].to_numpy()
    return pd.Series(
        [[a[-6:] for a in zeile if a not in ("NULL", "")] for zeile in werte],
        index=df.index, name="ARTIKEL",
    )


def artikel_lang(df: pd.DataFrame) -> pd.DataFrame:
    """Teil b: 'lange' Darstellung - eine Zeile je (Bestellung, Artikel)."""
    lang = artikel_liste(df).explode().dropna().rename("ARTIKELNUMMER").to_frame()
    lang.insert(0, SCHLUESSEL, df.loc[lang.index, SCHLUESSEL].to_numpy())
    return lang.reset_index(drop=True)


def basis_merkmale(df: pd.DataFrame) -> pd.DataFrame:
    """Alle Merkmale, die zeilenweise und ohne Blick auf das Zielattribut berechnet werden.

    ALTER bleibt bei fehlendem Geburtsdatum leer (NaN); der Ersatzwert wird in der Klasse
    Aufbereitung aus den Trainingsdaten gelernt.
    """
    m = pd.DataFrame(index=df.index)

    for s in JA_NEIN:
        m[s] = (df[s] == "ja").astype(int)

    # Name Karten-/Kontoinhaber = Name Lieferadresse (leer bei Rechnung)
    m["Z_LAST_NAME_ja"] = (df["Z_LAST_NAME"] == "ja").astype(int)
    m["Z_LAST_NAME_nein"] = (df["Z_LAST_NAME"] == "nein").astype(int)

    for z in ZAHLMETHODEN:
        m[f"Z_METHODE_{z}"] = (df["Z_METHODE"] == z).astype(int)
    for k in KARTENARTEN:
        m[f"Z_CARD_ART_{k}"] = (df["Z_CARD_ART"] == k).astype(int)

    # Gültigkeit "MM.JJJJ" -> Restlaufzeit in Monaten zum Stichtag.
    # Das Feld ist bei allen Zahlungsmethoden gefüllt, auch bei Rechnung und Lastschrift.
    monat = pd.to_numeric(df["Z_CARD_VALID"].str[:2], errors="coerce")
    jahr = pd.to_numeric(df["Z_CARD_VALID"].str[-4:], errors="coerce")
    m["KARTE_RESTMONATE"] = ((jahr - STICHTAG.year) * 12 + (monat - STICHTAG.month)).fillna(0)

    m["WERT_BEST"] = _zahl(df["WERT_BEST"])
    m["ANZ_BEST"] = _zahl(df["ANZ_BEST"])
    m["WERT_JE_ARTIKEL"] = m["WERT_BEST"] / m["ANZ_BEST"].clip(lower=1)
    m["SESSION_TIME"] = _zahl(df["SESSION_TIME"])

    for t in WOCHENTAGE:
        m[f"TAG_{t}"] = (df["TAG_BEST"] == t).astype(int)

    # Uhrzeit: nur die Zeit ist relevant; zyklisch kodiert (23 Uhr liegt neben 0 Uhr)
    zeit = pd.to_datetime(df["TIME_BEST"], errors="coerce")
    stunde = zeit.dt.hour + zeit.dt.minute / 60
    m["STUNDE"] = stunde
    m["STUNDE_SIN"] = np.sin(2 * np.pi * stunde / 24)
    m["STUNDE_COS"] = np.cos(2 * np.pi * stunde / 24)
    m["NACHT"] = ((stunde < 6) | (stunde >= 23)).astype(int)

    # Geburtsdatum: Platzhalter 1899-12-30 = nicht angegeben
    geb_fehlt = df["B_GEBDATUM"].str.startswith(PLATZHALTER_DATUM)
    geb = pd.to_datetime(df["B_GEBDATUM"], errors="coerce")
    alter = (STICHTAG - geb).dt.days / 365.25
    m["GEBDATUM_FEHLT"] = geb_fehlt.astype(int)
    m["ALTER"] = alter.where(~geb_fehlt, np.nan)
    m["MINDERJAEHRIG"] = ((alter < 18) & ~geb_fehlt).astype(int)

    # Kundenhistorie
    m["ANZ_BEST_GES"] = _zahl(df["ANZ_BEST_GES"])
    m["WERT_BEST_GES"] = _zahl(df["WERT_BEST_GES"])
    lb_fehlt = df["DATUM_LBEST"].str.startswith(PLATZHALTER_DATUM)
    lb = pd.to_datetime(df["DATUM_LBEST"], errors="coerce")
    m["TAGE_SEIT_LBEST"] = (STICHTAG - lb).dt.days.where(~lb_fehlt, 0).clip(lower=0)
    m["MAHN_AKT"] = _zahl(df["MAHN_AKT"])
    m["MAHN_HOECHST"] = _zahl(df["MAHN_HOECHST"])

    # Summen der Prüf-/Fehlerkennzeichen
    m["CHK_SUMME"] = m[[s for s in JA_NEIN if s.startswith("CHK_")]].sum(axis=1)
    m["FAIL_SUMME"] = m[[s for s in JA_NEIN if s.startswith("FAIL_")]].sum(axis=1)

    # Teil b: Warenkorb-Merkmale aus der Artikelliste.
    # Die erste Ziffer der Artikelnummer wird als Warengruppe interpretiert.
    artikel = artikel_liste(df)
    for g in WARENGRUPPEN:
        m[f"WG_{g}_ANZ"] = artikel.map(lambda l, g=g: sum(a[0] == g for a in l))
    m["WG_VERSCHIEDEN"] = artikel.map(lambda l: len({a[0] for a in l}))
    m["ARTIKEL_DOPPELT"] = artikel.map(lambda l: len(l) - len(set(l)))
    return m.astype(float)


class ArtikelRisiko(BaseEstimator, TransformerMixin):
    """Geglättete Betrugsquote je Artikel (Target Encoding).

    Für jeden Artikel: (Betrugsfälle + glaettung * Gesamtquote) / (Anzahl + glaettung).
    Je Bestellung werden Maximum und Mittelwert über den Warenkorb gebildet.
    Wichtig gegen Data Leakage: Beim Training (fit_transform) erhält jede Bestellung
    Quoten, die OHNE sie selbst berechnet wurden (Out-of-Fold).
    """

    def __init__(self, glaettung: float = 50.0, folds: int = 5, seed: int = 42):
        self.glaettung = glaettung
        self.folds = folds
        self.seed = seed

    def _lerne(self, artikel: pd.Series, y: np.ndarray):
        basis = float(np.mean(y))
        lang = pd.DataFrame({"a": artikel, "y": y}).explode("a").dropna()
        stat = lang.groupby("a")["y"].agg(["sum", "count"])
        quote = (stat["sum"] + self.glaettung * basis) / (stat["count"] + self.glaettung)
        return quote.to_dict(), basis

    @staticmethod
    def _wende_an(artikel: pd.Series, quote: dict, basis: float) -> np.ndarray:
        aus = np.empty((len(artikel), 2))
        for i, liste in enumerate(artikel):
            q = [quote.get(a, basis) for a in liste] or [basis]
            aus[i] = (max(q), sum(q) / len(q))
        return aus

    def fit(self, artikel: pd.Series, y):
        self.quote_, self.basis_ = self._lerne(artikel, np.asarray(y))
        return self

    def transform(self, artikel: pd.Series) -> np.ndarray:
        return self._wende_an(artikel, self.quote_, self.basis_)

    def fit_transform(self, artikel: pd.Series, y=None, **kw):
        y = np.asarray(y)
        self.fit(artikel, y)
        aus = np.empty((len(artikel), 2))
        kf = StratifiedKFold(self.folds, shuffle=True, random_state=self.seed)
        for tr, te in kf.split(np.zeros(len(y)), y):
            quote, basis = self._lerne(artikel.iloc[tr], y[tr])
            aus[te] = self._wende_an(artikel.iloc[te], quote, basis)
        return aus


class Aufbereitung(BaseEstimator, TransformerMixin):
    """Rohdaten (DataFrame mit Textspalten) -> numerische Merkmalsmatrix.

    BESTELLIDENT (Schlüsselspalte) und TARGET_BETRUG gehen nicht in die Merkmale ein.
    """

    def __init__(self, artikel_risiko: bool = True, glaettung: float = 50.0):
        self.artikel_risiko = artikel_risiko
        self.glaettung = glaettung

    def _basis(self, df, lernen: bool):
        m = basis_merkmale(df)
        if lernen:
            # Ersatzwert für fehlendes Alter: Median der Trainingsdaten (nicht der neuen Daten)
            self.alter_median_ = float(m["ALTER"].median())
            self.merkmale_ = list(m.columns) + (
                ["ARTIKEL_RISIKO_MAX", "ARTIKEL_RISIKO_MITTEL"] if self.artikel_risiko else [])
        m["ALTER"] = m["ALTER"].fillna(self.alter_median_)
        return m

    def fit(self, df, y=None):
        self._basis(df, lernen=True)
        if self.artikel_risiko:
            self.risiko_ = ArtikelRisiko(self.glaettung).fit(artikel_liste(df), y)
        return self

    def transform(self, df):
        m = self._basis(df, lernen=False)
        if self.artikel_risiko:
            r = self.risiko_.transform(artikel_liste(df))
            m["ARTIKEL_RISIKO_MAX"], m["ARTIKEL_RISIKO_MITTEL"] = r[:, 0], r[:, 1]
        return m

    def fit_transform(self, df, y=None, **kw):
        m = self._basis(df, lernen=True)
        if self.artikel_risiko:
            self.risiko_ = ArtikelRisiko(self.glaettung)
            r = self.risiko_.fit_transform(artikel_liste(df), y)
            m["ARTIKEL_RISIKO_MAX"], m["ARTIKEL_RISIKO_MITTEL"] = r[:, 0], r[:, 1]
        return m

    def get_feature_names_out(self, input_features=None):
        return np.array(self.merkmale_)
