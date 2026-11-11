---
theme: default
title: Betrugserkennung im Online-Handel
info: Projekte und Fallstudien in der Wirtschaftsinformatik – Teil Data Mining
colorSchema: light
aspectRatio: 16/9
transition: none
fonts:
  provider: none
  sans: Helvetica Neue, Helvetica, Arial, sans-serif
  mono: Menlo, Consolas, monospace
layout: cover
class: text-center
---

# Betrugserkennung im Online-Handel

Vorhersage nicht bezahlter Bestellungen mit Entscheidungsbaum, Random Forest und neuronalem Netz

<div class="mt-10 text-sm opacity-80">

Projekte und Fallstudien in der Wirtschaftsinformatik · Teil Data Mining · Prof. Dr. Jürgen Priemer

Vorname Nachname · Vorname Nachname · Vorname Nachname

11.12.2026

</div>

<!--
SPRECHER 1 (Folien 1–7, ca. 8 Minuten)

Begrüßung, Gruppe vorstellen. Thema in einem Satz: Wir sagen vorher, welche Online-Bestellungen nicht bezahlt werden.
TODO: Namen auf der Folie eintragen.
-->

---

# Agenda

1. Problemstellung und Daten
2. **Teil a:** Analyse des Zielattributs
3. **Teil b:** Die Spalten ANUMMER_01 bis ANUMMER_10
4. Datenaufbereitung
5. **Teil c:** Drei Verfahren, Ergebnisse und Verbesserung
6. **Teil d:** Vorhersage für die neuen Bestellungen
7. Fazit

<!--
Kurz halten (20 Sekunden). Der Aufbau folgt den Teilaufgaben a bis d.
-->

---

# Problemstellung

<div class="grid grid-cols-2 gap-10">
<div>

**Ausgangslage**

- Online-Händler liefert vor Zahlungseingang (Rechnung, Lastschrift, Karte)
- Ein Teil der Bestellungen wird nie bezahlt
- Frage: Welche Bestellung ist Betrug?

**Aufgabe**

- Binäre Klassifikation, überwachtes Lernen
- Zielattribut `TARGET_BETRUG` (ja / nein)

</div>
<div>

**Daten**

| | Zeilen | Zielattribut |
|---|---:|---|
| Trainingsdaten | 30.000 | bekannt |
| Klassifizierungsdaten | 20.000 | gesucht |

43 Attribute je Bestellung: Kunde, Zahlung, Warenkorb, Prüfkennzeichen, Historie

**Werkzeug:** Python mit scikit-learn, Vorgehen nach CRISP-DM

</div>
</div>

<!--
Die Daten stammen aus 2005 (vermutlich DATA-MINING-CUP 2005).
Werkzeug war frei wählbar: Wir haben Python genommen, weil sich damit die Umformung in Teil b und die Verbesserungsmaßnahme in Teil c praktisch umsetzen lassen. Alles ist als Skript reproduzierbar im Repository.
-->

---

# Teil a: Das Zielattribut ist stark unausgewogen

<div class="grid grid-cols-2 gap-8 items-center">
<img src="/bilder/a_klassenverteilung.png" class="h-80" />
<div>

- Nur **1.746 von 30.000** Bestellungen sind Betrug (5,8 %)
- Verhältnis rund **16 : 1**

**Warum erschwert das das Data Mining?**

- Wer immer „nein“ sagt, hat **94,2 % Accuracy** und findet keinen einzigen Betrug
- Lernverfahren minimieren die Gesamtfehler und bevorzugen die Mehrheitsklasse
- Wenige Beispiele für die interessante Klasse
- Die beiden Fehlerarten kosten unterschiedlich viel

</div>
</div>

<!--
Das ist die zentrale Beobachtung der ganzen Arbeit. Bitte den Satz mit den 94,2 % betonen, er kommt in Teil c wieder.
Konsequenz: Accuracy ist hier das falsche Maß. Wir schauen auf Precision, Recall und F1 für die Klasse „ja“.
-->

---

# Teil a: Kein Merkmal trennt die Klassen deutlich

<img src="/bilder/a_betrugsquote_merkmale.png" class="h-90 mx-auto" />

<div class="text-sm mt-2">

Neukunden 8,1 % statt 3,5 % · ohne E-Mail 9,8 % · Kundenkarte nur 1,2 % · Selbst in auffälligen Gruppen sind über 75 % der Bestellungen regulär

</div>

<!--
Gestrichelte Linie = Durchschnitt 5,8 %.
Es gibt erkennbare Risikofaktoren: Neukunde, keine E-Mail, Sonntag, hohe Mahnstufe. Aber nichts davon ist ein eindeutiges Signal. Das lässt erwarten, dass die Modelle nur mäßig trennen können.
Außerdem aufgefallen: Fehlende Werte sind als Datum 30.12.1899 kodiert (Geburtsdatum bei 9,8 %, letzte Bestellung bei 52,9 %).
-->

---

# Teil b: Die ANUMMER-Spalten sind der Warenkorb

<div class="grid grid-cols-2 gap-8 text-sm items-center">
<div>

**Was steckt dahinter?**

Die Artikelnummern der bestellten Artikel. Eine 1:n-Beziehung (Bestellung zu Positionen), in eine Zeile gepresst.

**Warum ist das ungünstig?**

- Spaltenposition ist bedeutungslos: derselbe Artikel steht mal in `_01`, mal in `_03`
- **85,6 % der Zellen sind NULL**
- Nummern sind nominal, sehen aber wie Zahlen aus
- 560 Ausprägungen: Gefahr von Overfitting
- Maximal 10 Artikel, 41 Nummern mit führender Null

</div>
<div>

<img src="/bilder/b_artikelnummern.png" class="w-full" />

</div>
</div>

<!--
Links im Bild: Schon die zweite Spalte ist nur in 26 % der Zeilen belegt, die zehnte nie.
Ein Werkzeug würde die Nummern als Zahl einlesen und Regeln wie „Artikelnummer größer 400.000“ bilden. Das ist fachlich sinnlos.
-->

---

# Teil b: Unsere Umformung

<div class="grid grid-cols-2 gap-8">
<div>

**1. Lange Form** (eine Zeile je Position)

| BESTELLIDENT | ARTIKELNUMMER |
|---:|---:|
| 1 | 500476 |
| 1 | 603397 |
| 3 | 503950 |

43.266 Positionen, 560 Artikel

</div>
<div>

**2. Warenkorb-Merkmale je Bestellung**

- Anzahl Artikel je Warengruppe (1. Ziffer)
- Anzahl verschiedener Warengruppen
- doppelt bestellte Artikel

**3. Betrugsquote je Artikel** (getestet)

</div>
</div>

<div class="mt-4 p-3 bg-gray-100 rounded text-sm">

**Ergebnis:** Warengruppe 4 ist auffällig (7,3 % statt 4,9 bis 5,8 %) und wird vom Entscheidungsbaum genutzt. Die Betrugsquote je Artikel bringt nichts (AUC 0,749 ohne, 0,747 mit): nur rund 77 Bestellungen je Artikel.

</div>

<!--
Die erste Ziffer als Warengruppe ist eine Annahme, wir haben keine Artikelstammdaten.
Ehrlich sagen: Die Umformung ist fachlich richtig, der Gewinn für die Vorhersage ist aber klein. Wir haben auch das negative Ergebnis geprüft und dokumentiert.

ÜBERGABE an Sprecher 2.
-->

---

# Datenaufbereitung: 43 Spalten werden 61 Merkmale

<div class="text-xs tabelle-kompakt">

| Rohdaten | Aufbereitung |
|---|---|
| 17 ja/nein-Attribute | 1 / 0 |
| Zahlungsmethode, Kartenart, Wochentag | eine 0/1-Spalte je Ausprägung |
| `TIME_BEST` | nur Uhrzeit, zyklisch kodiert |
| `B_GEBDATUM` (Platzhalter 30.12.1899) | Alter + Kennzeichen „fehlt“ |
| `DATUM_LBEST` | Tage seit letzter Bestellung |
| `Z_CARD_VALID` | Restlaufzeit der Karte in Monaten |
| `CHK_…`, `FAIL_…` | zusätzlich Summe der Kennzeichen |
| `ANUMMER_01` bis `_10` | Warenkorb-Merkmale |
| `BESTELLIDENT` | entfernt (Schlüsselspalte) |

</div>

<!--
SPRECHER 2 (Folien 8–14, ca. 9 Minuten)

Wichtig: Dieselben Schritte laufen für Trainings- und Klassifizierungsdaten. Die Schlüsselspalte darf nicht ins Modell, das stand auch im Skript.
Für das neuronale Netz werden die Merkmale zusätzlich standardisiert.
-->

---

# Teil c: Versuchsaufbau

<div class="grid grid-cols-2 gap-10">
<div>

**Aufteilung (Holdout)**

- 80 % Training: 24.000 Bestellungen
- **20 % Test: 6.000 Bestellungen**, davon 349 Betrug
- stratifiziert, fester Zufallsstartwert
- Parameter und Schwellenwerte nur per Kreuzvalidierung auf den Trainingsdaten

**Kennzahlen** (positiv = Betrug)

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- Accuracy = (TP + TN) / alle

</div>
<div>

**Drei Verfahren**

| Verfahren | Einstellung |
|---|---|
| Entscheidungsbaum | Tiefe 6, mind. 50 je Blatt |
| Random Forest | 300 Bäume, mind. 20 je Blatt |
| Neuronales Netz | 1 verdeckte Schicht, 16 Neuronen |

Drei unterschiedliche Ansätze: ein interpretierbarer Baum, ein Ensemble, ein Netz

</div>
</div>

<!--
Precision: Wie viele unserer Betrugsmeldungen stimmen? Recall: Wie viele der echten Betrugsfälle finden wir?
Die Testdaten wurden nur für die Bewertung am Ende benutzt.
-->

---

# Stufe 1: Ohne Gegenmaßnahme findet kein Verfahren Betrug

<img src="/bilder/c_konfusion_1_basis.png" class="h-80 mx-auto" />

<div class="text-center mt-2">

Alle drei Verfahren sagen 6.000-mal „nein“: **Accuracy 94,2 %, Recall 0 %**

</div>

<!--
Das ist genau das triviale Modell aus Teil a. Die Beobachtung von dort bestätigt sich vollständig.
Die Modelle haben schon etwas gelernt, aber keine Bestellung kommt über 50 % Betrugswahrscheinlichkeit.
-->

---

# Verbesserung: zwei Maßnahmen

<div class="grid grid-cols-2 gap-10">
<div>

### 1. Klassen beim Training ausgleichen

- **Baum und Random Forest:** Klassengewichte. Ein Betrugsfall zählt rund 16-mal so viel.
- **Neuronales Netz:** Oversampling. Betrugsfälle werden vervielfacht.
- Nur im Trainingsanteil, Testdaten bleiben unverändert

</div>
<div>

### 2. Schwellenwert anpassen

- Statt fest 0,5: Schwelle mit dem besten F1-Score
- bestimmt per 5-facher Kreuzvalidierung auf den Trainingsdaten
- Idee aus der Vorlesung: nicht pauschal bei 50 % abschneiden

</div>
</div>

<div class="mt-6 text-sm opacity-80">

Ebenfalls getestet beim neuronalen Netz: SMOTE und Undersampling. Beide nicht besser als einfaches Oversampling.

</div>

<!--
Das beantwortet die Frage „Was können Sie zur Verbesserung tun?“ und wir haben es auch praktisch umgesetzt.
-->

---

# Stufe 2: Mit Ausgleich werden 44 bis 67 % erkannt

<img src="/bilder/c_konfusion_2_ausgleich.png" class="h-80 mx-auto" />

<div class="text-center mt-2">

Aber viele Fehlalarme, und die Accuracy **sinkt** auf 72 bis 85 %, obwohl die Modelle nützlicher sind

</div>

<!--
Beispiel neuronales Netz: 1.796 Meldungen, davon 235 echter Betrug.
Die Accuracy liegt jetzt unter den 94,2 % des trivialen Modells. Das zeigt noch einmal, dass Accuracy hier das falsche Maß ist.
-->

---

# Stufe 3: Angepasster Schwellenwert senkt die Fehlalarme

<img src="/bilder/c_konfusion_3_schwellenwert.png" class="h-80 mx-auto" />

<div class="text-center mt-2">

Die drei Verfahren liegen eng beieinander: **Precision 19 bis 21 %, Recall 35 bis 41 %**

</div>

<!--
Schwellenwerte: Baum 0,70, Random Forest 0,52, Netz 0,68.
Der F1-Score steigt bei allen dreien gegenüber Stufe 2.
-->

---

# Stellungnahme zu den Ergebnissen

<div class="grid grid-cols-2 gap-8 items-center">
<div>

- **Die Beobachtung aus a) war entscheidend:** ohne Ausgleich nutzlos trotz 94 % Accuracy
- **Nützlich, aber nicht perfekt:** Der Random Forest markiert 12,6 % der Bestellungen und findet darin 41 % der Betrugsfälle (Lift 3,3)
- Vier von fünf Meldungen sind Fehlalarme
- **Die Grenze liegt in den Daten:** drei sehr verschiedene Verfahren, fast gleiche Trennschärfe (AUC 0,71 bis 0,75)
- Kein Overfitting: Kreuzvalidierung und Test stimmen überein

</div>
<img src="/bilder/c_precision_recall.png" class="w-full" />
</div>

<!--
Fachliche Konsequenz: Markierte Bestellungen nicht ablehnen, sondern nur sichere Zahlungsarten anbieten oder manuell prüfen. Dann ist ein Fehlalarm billig.
Der wirtschaftlich beste Schwellenwert hängt von den Kosten ab, die in der Aufgabe nicht angegeben sind. Deshalb F1 als neutrales Kriterium.

ÜBERGABE an Sprecher 3.
-->

---

# Was nutzen die Modelle?

<div class="grid grid-cols-5 gap-6 items-center">
<div class="col-span-3">
<img src="/bilder/c_entscheidungsbaum.png" class="w-full" />
</div>
<div class="col-span-2">
<img src="/bilder/c_merkmalswichtigkeit.png" class="w-full" />
</div>
</div>

<div class="text-sm mt-3">

Der Baum fragt zuerst nach Neukunde, dann nach E-Mail, Prüfkennzeichen und bisherigem Bestellwert. Das passt zur Analyse aus Teil a.

</div>

<!--
SPRECHER 3 (Folien 15–20, ca. 7 Minuten)

Hinweis zum rechten Bild: Das Wichtigkeitsmaß des Random Forest bevorzugt stetige Merkmale mit vielen Werten, die Reihenfolge ist nur eine grobe Orientierung.
WG_4_ANZ im Baum ist ein Merkmal aus unserer Umformung der Artikelnummern.
-->

---

# Teil d: Wir wählen den Random Forest

| Kreuzvalidierung (Training) | AUC | F1 |
|---|---:|---:|
| Entscheidungsbaum | 0,717 | 0,233 |
| **Random Forest** | **0,749** | **0,268** |
| Neuronales Netz | 0,744 | 0,268 |

- **Beste Trennschärfe** und gemeinsam bester F1-Score
- **Robust:** schon ohne Schwellenwert-Anpassung ausgewogen, Schwelle 0,52 nahe am Standard
- **Einfach:** keine Skalierung, kein Oversampling, Klassengewichte direkt unterstützt
- Das Netz ist auf den Testdaten minimal besser (F1 0,263 statt 0,260): Zufallsbereich

<!--
Wichtig: Die Wahl wurde anhand der Kreuzvalidierung getroffen, nicht anhand der Testdaten. Sonst würden wir uns das Verfahren aussuchen, das zufällig auf diesen 6.000 Bestellungen am besten aussieht.
-->

---

# Teil d: Der Prozess

<img src="/bilder/d_prozess.png" class="h-80 mx-auto" />

<div class="text-center text-sm mt-2">

Endgültiges Training auf allen 30.000 Trainingsdaten, inklusive Verbesserungsmaßnahme

</div>

<!--
Oben das Training, unten die Anwendung. Die Aufbereitung ist in beiden Zeilen identisch.
Der Schwellenwert wird wieder per Kreuzvalidierung bestimmt und ergibt erneut 0,52.
-->

---

# Teil d: Umsetzung – Schwellenwert bestimmen

```python
modell = baue_modell("Random Forest", ausgleich=True)   # class_weight="balanced_subsample"

cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
p_oof = cross_val_predict(modell, X, y, cv=cv, method="predict_proba")[:, 1]
kandidaten = np.round(np.arange(0.05, 0.951, 0.01), 2)
f1 = [f1_score(y, p_oof >= s) for s in kandidaten]
schwelle = float(kandidaten[int(np.argmax(f1))])
```

```text
Schwellenwert: 0.52   F1 = 0.263
Kreuzvalidierung: TP=727  FP=3055  FN=1019  TN=25199
Precision = 19.2%   Recall = 41.6%   Accuracy = 86.4%
```

<!--
Code und Ausgabe aus dem Notebook analyse/betrug_vorhersage.ipynb.
Jede Trainingsbestellung bekommt in der Kreuzvalidierung einen Score von einem Modell, das sie nicht gesehen hat. Schwelle mit dem besten F1: 0,52.
-->

---

# Teil d: Umsetzung – Training und Vorhersage

```python
modell.fit(X, y)                                  # alle 30.000 Trainingsdaten
score = modell.predict_proba(neu)[:, 1]           # 20.000 neue Bestellungen
vorhersage = pd.DataFrame({SCHLUESSEL: neu[SCHLUESSEL],
                           ZIEL: np.where(score >= schwelle, "ja", "nein"),
                           "BETRUG_SCORE": score.round(4)})
vorhersage.to_csv("../ergebnisse/Klassifizierungsdaten_Vorhersage.csv", sep=";", decimal=",")
```

```text
TARGET_BETRUG            BESTELLIDENT;TARGET_BETRUG;BETRUG_SCORE
nein    17522            2;nein;0,1993
ja       2478            7;nein;0,3853
Anteil 'ja': 12.39%      11;ja;0,6073
```

<!--
Training auf allen 30.000 Trainingsdaten, dann Vorhersage für die 20.000 neuen Bestellungen. 2.478-mal „ja“.
Rechts in der Ausgabe die ersten Zeilen der Ergebnisdatei.
Falls gewünscht, kann das Notebook live gezeigt werden.
-->

---

# Teil d: Ergebnis

<div class="grid grid-cols-2 gap-8 items-center">
<div>

Von 20.000 neuen Bestellungen:

- **2.478 „ja“** (12,4 %)
- 17.522 „nein“ (87,6 %)

**Erwartung laut Testdaten**

- etwa jede fünfte Meldung ist echter Betrug
- rund 40 % aller Betrugsfälle werden erfasst

**Abgabe:** `Klassifizierungsdaten_Vorhersage.csv` mit BESTELLIDENT, TARGET_BETRUG und Score

</div>
<img src="/bilder/d_score_verteilung.png" class="w-full" />
</div>

<!--
Der Anteil von 12,4 % liegt bewusst über der Betrugsquote von 5,8 %: Wir nehmen Fehlalarme in Kauf, um mehr Betrug zu finden.
Der Score ist eine Rangfolge, keine echte Wahrscheinlichkeit. Der Händler kann damit priorisieren.
-->

---

# Fazit

- **a)** Nur 5,8 % Betrug: Accuracy ist unbrauchbar, Verfahren sagen sonst immer „nein“
- **b)** ANUMMER-Spalten sind ein breit abgelegter Warenkorb. Umgeformt in lange Form und Warenkorb-Merkmale, Zusatznutzen klein
- **c)** Ohne Gegenmaßnahme 0 % Recall. Mit Klassenausgleich und Schwellenwert 35 bis 41 % Recall bei 19 bis 21 % Precision
- **d)** Random Forest gewählt, 2.478 von 20.000 Bestellungen als Betrug markiert

<div class="mt-6 p-3 bg-gray-100 rounded">

**Einsatz als Vorfilter:** Ein Achtel der Bestellungen enthält rund 40 % der Betrugsfälle. Für diese nur sichere Zahlungsarten anbieten oder manuell prüfen.

</div>

**Ausblick:** Artikelstammdaten, Bestelldatum, echte Kostenmatrix, Boosting-Verfahren

<!--
Schlusssatz: Das Modell ersetzt keine Prüfung, aber es sagt dem Händler, wo er zuerst hinschauen soll.
-->

---
layout: center
class: text-center
---

# Vielen Dank

Fragen?

<div class="text-sm opacity-70 mt-8">

Code, Ergebnisdateien und Ausarbeitung liegen im GitHub-Repository

</div>

<!--
Mögliche Fragen:
- Warum Python statt KNIME? Werkzeug war frei; Umformung und Ausgleich ließen sich so sauber umsetzen und reproduzieren.
- Warum F1 für den Schwellenwert? Keine Kostenangaben in der Aufgabe.
- Warum nur 19 % Precision? Die Attribute enthalten wenig Signal; drei Verfahren kommen auf dieselbe Grenze.
- Was ist class_weight? Fehler bei Betrugsfällen werden beim Training rund 16-fach gewichtet.
-->

<style>
.tabelle-kompakt td, .tabelle-kompakt th { padding: 0.3rem 0.5rem; }
</style>
