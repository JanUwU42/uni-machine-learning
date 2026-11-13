---
theme: default
title: Betrugserkennung im Online-Handel
info: Projekte und Fallstudien in der Wirtschaftsinformatik – Teil Data Mining
colorSchema: auto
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

Vorhersage nicht bezahlter Bestellungen mit logistischer Regression, Random Forest und neuronalem Netz

<div class="mt-10 text-sm opacity-80">

Projekte und Fallstudien in der Wirtschaftsinformatik · Teil Data Mining · Prof. Dr. Jürgen Priemer

Vorname Nachname · Vorname Nachname · Vorname Nachname

11.12.2026

</div>

<!--
SPRECHER 1 (Folien 1–7, ca. 7 Minuten)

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
Die Daten stammen aus 2005 (DATA-MINING-CUP 2005).
Werkzeug war frei wählbar: Wir haben Python genommen, weil sich damit die Umformung in Teil b und die Verbesserungsmaßnahmen in Teil c praktisch umsetzen lassen. Alles ist als Skript reproduzierbar im Repository.
-->

---

# Teil a: Das Zielattribut ist stark unausgewogen

<div class="grid grid-cols-2 gap-8 items-center">
<Bild name="a_klassenverteilung" class="h-80" />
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

<Bild name="a_betrugsquote_merkmale" class="h-90 mx-auto" />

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

<div class="grid grid-cols-2 gap-8 text-sm">
<div>

**Was steckt dahinter?**

Die Artikelnummern der bestellten Artikel. Eine 1:n-Beziehung (Bestellung zu Positionen), in eine Zeile gepresst.

</div>
<div>

**Warum ist das ungünstig?**

- Spaltenposition ist bedeutungslos
- **85,6 % der Zellen sind NULL**
- Nummern sind nominal, sehen aber wie Zahlen aus
- 560 Ausprägungen: Gefahr von Overfitting

</div>
</div>

<Bild name="b_artikelnummern" class="h-58 mx-auto mt-3" />

<!--
Links im Bild: Schon die zweite Spalte ist nur in 26 % der Zeilen belegt, die zehnte nie.
Derselbe Artikel steht mal in Spalte 01, mal in 03. Ein Lernverfahren sieht darin zehn verschiedene Attribute.
Ein Werkzeug würde die Nummern als Zahl einlesen und Regeln wie „Artikelnummer größer 400.000“ bilden. Das ist fachlich sinnlos.
Außerdem: höchstens 10 Artikel möglich, 41 Nummern stehen mit führender Null in den Daten.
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

<div class="mt-4 kasten text-sm">

**Ergebnis:** Warengruppe 4 ist auffällig (7,3 % statt 4,9 bis 5,8 %) und wird von den Modellen genutzt. Die Betrugsquote je Artikel bringt nichts (AUC 0,751 ohne, 0,748 mit): nur rund 77 Bestellungen je Artikel.

</div>

<!--
Die erste Ziffer als Warengruppe ist eine Annahme, wir haben keine Artikelstammdaten.
Ehrlich sagen: Die Umformung ist fachlich richtig, der Gewinn für die Vorhersage ist aber klein. Wir haben auch das negative Ergebnis geprüft und dokumentiert.

ÜBERGABE an Sprecher 2.
-->

---

# Datenaufbereitung: 43 Spalten werden 61 Merkmale

<div class="text-sm tabelle-kompakt">

| Rohdaten | Aufbereitung |
|---|---|
| 17 ja/nein-Attribute | 1 / 0 |
| Zahlungsmethode, Kartenart, Wochentag | eine 0/1-Spalte je Ausprägung |
| `TIME_BEST` | nur Uhrzeit, zyklisch kodiert |
| `B_GEBDATUM` (Platzhalter 30.12.1899) | Alter + Kennzeichen „fehlt“ |
| `DATUM_LBEST` | Tage seit letzter Bestellung |
| `Z_CARD_VALID` | Restlaufzeit in Monaten |
| `CHK_…`, `FAIL_…` | zusätzlich Summe der Kennzeichen |
| `ANUMMER_01` bis `_10` | Warenkorb-Merkmale |
| `BESTELLIDENT` | entfernt (Schlüsselspalte) |

</div>

<!--
SPRECHER 2 (Folien 8–15, ca. 9 Minuten)

Wichtig: Dieselben Schritte laufen für Trainings- und Klassifizierungsdaten. Ersatzwerte (z. B. das mittlere Alter) werden nur aus den Trainingsdaten gelernt. Die Schlüsselspalte darf nicht ins Modell.
Für logistische Regression und neuronales Netz werden die Merkmale zusätzlich standardisiert.
-->

---

# Teil c: Versuchsaufbau

<div class="grid grid-cols-2 gap-10">
<div>

**Aufteilung (Holdout)**

- 80 % Training: 24.000 Bestellungen
- **20 % Test: 6.000 Bestellungen**, davon 349 Betrug
- stratifiziert, fester Zufallsstartwert
- Parameter, Schwellenwerte und Wahl des Verfahrens nur per Kreuzvalidierung auf den Trainingsdaten

**Kennzahlen** (positiv = Betrug)

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- Accuracy = (TP + TN) / alle

</div>
<div>

**Drei Verfahren aus drei Familien**

<div class="text-sm">

| Verfahren | gewählte Parameter |
|---|---|
| Logistische Regression | lineares Modell, C = 10 |
| Random Forest | 300 Bäume, mind. 20 je Blatt |
| Neuronales Netz | 16 Neuronen, α = 1 |

</div>

Parameter je Verfahren aus einem kleinen Raster gewählt (höchste AUC)

</div>
</div>

<!--
Precision: Wie viele unserer Betrugsmeldungen stimmen? Recall: Wie viele der echten Betrugsfälle finden wir?
Drei bewusst unterschiedliche Ansätze: ein lineares Modell als Messlatte, ein Ensemble aus Entscheidungsbäumen, ein neuronales Netz.
Die Testdaten wurden nur für die Bewertung am Ende benutzt.
Beim neuronalen Netz ist die Parameterwahl am wichtigsten: mit zu schwacher Regularisierung AUC 0,69 statt 0,75.
-->

---

# Stufe 1: Ohne Gegenmaßnahme kein Betrug erkannt

<Bild name="c_konfusion_1" class="h-80 mx-auto" />

<div class="text-center mt-2">

Alle drei Verfahren sagen praktisch immer „nein“: **Accuracy 94,2 %, Recall höchstens 1,4 %**

</div>

<!--
Das ist genau das triviale Modell aus Teil a. Die Beobachtung von dort bestätigt sich vollständig.
Die Modelle haben schon etwas gelernt, aber fast keine Bestellung kommt über 50 % Betrugswahrscheinlichkeit.
-->

---

# Verbesserung: zwei Ansatzpunkte

<div class="grid grid-cols-2 gap-10">
<div>

### A. Schwellenwert anpassen

- Modell bleibt unverändert
- „Betrug“ nicht erst ab 50 %, sondern ab der Schwelle mit dem besten F1-Score
- bestimmt per 5-facher Kreuzvalidierung auf den Trainingsdaten

</div>
<div>

### B. Klassen beim Training ausgleichen

- **Regression und Random Forest:** Klassengewichte. Ein Betrugsfall zählt rund 16-mal so viel.
- **Neuronales Netz:** Oversampling, nur im Trainingsanteil

</div>
</div>

<div class="mt-6 kasten text-sm">

Wir testen **A allein** (Stufe 2), **B allein** (Stufe 3) und **beides zusammen** (Stufe 4). Beim neuronalen Netz zusätzlich SMOTE und Undersampling verglichen: beide etwas schlechter als einfaches Oversampling (AUC 0,740 und 0,739 statt 0,744).

</div>

<!--
Das beantwortet die Frage „Was können Sie zur Verbesserung tun?“ und wir haben es auch praktisch umgesetzt.
A ändert nur die Entscheidungsregel, B ändert das Training.
-->

---

# Stufe 2: Der Schwellenwert allein genügt

<Bild name="c_konfusion_2" class="h-80 mx-auto" />

<div class="text-center mt-2">

Schwellen 0,12 bis 0,13 statt 0,5: **35 bis 40 % der Betrugsfälle erkannt, Precision rund 20 %**

</div>

<!--
Dieselben Modelle wie in Stufe 1, nur die Schwelle ist anders.
Random Forest: 679 Meldungen, davon 140 echter Betrug.
-->

---

# Stufe 3: Ausgleich allein überschießt

<Bild name="c_konfusion_3" class="h-80 mx-auto" />

<div class="text-center mt-2">

Recall 44 bis 73 %, aber sehr viele Fehlalarme. Die Accuracy **sinkt** auf 66 bis 85 %, obwohl die Modelle nützlicher sind als in Stufe 1

</div>

<!--
Beispiel logistische Regression: 2.195 Meldungen, davon 253 echter Betrug.
Die Accuracy liegt jetzt weit unter den 94,2 % des trivialen Modells. Das zeigt noch einmal, dass Accuracy hier das falsche Maß ist.
-->

---

# Stufe 4: Ausgleich und Schwellenwert zusammen

<Bild name="c_konfusion_4" class="h-80 mx-auto" />

<div class="text-center mt-2">

Precision 19 bis 21 %, Recall 34 bis 42 %: **praktisch dasselbe Ergebnis wie Stufe 2**

</div>

<!--
Schwellenwerte jetzt 0,52 bis 0,68, also nach oben verschoben.
Kernaussage für die nächste Folie: Stufe 4 ist nicht besser als Stufe 2.
-->

---

# Stellungnahme zu den Ergebnissen

<div class="grid grid-cols-2 gap-8 items-center">
<div>

- **Die Beobachtung aus a) war entscheidend:** ohne Gegenmaßnahme nutzlos trotz 94 % Accuracy
- **Der Schwellenwert ist der Hebel, nicht der Ausgleich:** Der Ausgleich verschiebt nur alle Wahrscheinlichkeiten nach oben, die Trennschärfe bleibt gleich
- **Nützlich, aber nicht perfekt:** Der Random Forest markiert 11,3 % der Bestellungen und findet darin 40 % der Betrugsfälle (Lift 3,5). Vier von fünf Meldungen sind Fehlalarme
- **Die Grenze liegt in den Daten:** drei verschiedene Verfahren, gleiche Trennschärfe (AUC 0,74)

</div>
<Bild name="c_precision_recall" class="w-full" />
</div>

<!--
Das zweite Ergebnis hatten wir so nicht erwartet: Die Modelle der Stufe 1 ordnen die Bestellungen schon richtig nach Risiko. Der Klassenausgleich ist bei diesen Daten möglich, aber nicht nötig.
Im Bild liegen alle sechs Kurven (drei Verfahren, mit und ohne Ausgleich) fast aufeinander.
Kein Overfitting: Kreuzvalidierung und Test stimmen überein (F1 0,275 und 0,272).
Fachliche Konsequenz: Markierte Bestellungen nicht ablehnen, sondern nur sichere Zahlungsarten anbieten oder manuell prüfen. Dann ist ein Fehlalarm billig.
Der wirtschaftlich beste Schwellenwert hängt von den Kosten ab, die in der Aufgabe nicht angegeben sind. Deshalb F1 als neutrales Kriterium.

ÜBERGABE an Sprecher 3.
-->

---

# Was nutzen die Modelle?

<Bild name="c_merkmale" class="h-84 mx-auto" />

<div class="text-sm mt-3">

Neukunde erhöht das Risiko am stärksten, E-Mail und Telefonnummer senken es. Das passt zur Analyse aus Teil a.

</div>

<!--
SPRECHER 3 (Folien 16–22, ca. 7 Minuten)

Links die logistische Regression: Die Koeffizienten lassen sich direkt lesen, orange erhöht das Risiko, blau senkt es.
Rechts der Random Forest. Hinweis: Dieses Wichtigkeitsmaß bevorzugt stetige Merkmale mit vielen Werten, die Reihenfolge ist nur eine grobe Orientierung.
WG_4_ANZ und WG_2_ANZ sind Merkmale aus unserer Umformung der Artikelnummern.
-->

---

# Teil d: Wir wählen den Random Forest

| Kreuzvalidierung (Training) | F1 nur Schwelle | AUC | F1 Ausgleich + Schwelle | AUC |
|---|---:|---:|---:|---:|
| Logistische Regression | 0,273 | 0,751 | 0,268 | 0,749 |
| **Random Forest** | **0,275** | **0,751** | 0,268 | 0,749 |
| Neuronales Netz | 0,275 | 0,748 | 0,273 | 0,744 |

- **F1 praktisch gleich:** Unterschiede kleiner als die Schwankung durch den Zufallsstartwert
- **Regel:** unter den gleichwertigen Varianten entscheidet die AUC
- **Stabil und einfach:** hängt am wenigsten vom Startwert ab, keine Skalierung, kein Resampling
- **Verbesserungsmaßnahme aus c):** der angepasste Schwellenwert

<!--
Wichtig: Die Wahl wurde anhand der Kreuzvalidierung getroffen, nicht anhand der Testdaten. Sonst würden wir uns das Verfahren aussuchen, das zufällig auf diesen 6.000 Bestellungen am besten aussieht.
Über fünf Startwerte schwankt F1 beim Random Forest zwischen 0,275 und 0,277, beim Netz zwischen 0,273 und 0,276.
Auf den Testdaten ist dieselbe Variante ebenfalls die beste (F1 0,272). Das bestätigt die Wahl, war aber nicht ihr Grund.
Ohne Klassengewichte ist der Score außerdem eine echte Schätzung der Betrugswahrscheinlichkeit.
-->

---

# Teil d: Der Prozess

<Bild name="d_prozess" class="h-80 mx-auto" />

<div class="text-center text-sm mt-2">

Endgültiges Training auf allen 30.000 Trainingsdaten, inklusive Verbesserungsmaßnahme

</div>

<!--
Oben das Training, unten die Anwendung. Die Aufbereitung ist in beiden Zeilen identisch.
Der Schwellenwert wird wieder per Kreuzvalidierung bestimmt und ergibt erneut 0,12.
-->

---

# Teil d: Umsetzung – Schwellenwert bestimmen

```python
modell = baue_modell("Random Forest", ausgleich=False)

cv = StratifiedKFold(5, shuffle=True, random_state=SEED)
p_oof = cross_val_predict(modell, X, y, cv=cv, method="predict_proba")[:, 1]
kandidaten = np.round(np.arange(0.01, 0.951, 0.01), 2)
f1 = [f1_score(y, p_oof >= s) for s in kandidaten]
schwelle = float(kandidaten[int(np.argmax(f1))])
```

```text
Schwellenwert: 0.12   F1 = 0.272
Kreuzvalidierung: TP=699  FP=2693  FN=1047  TN=25561
Precision = 20.6%   Recall = 40.0%   Accuracy = 87.5%
```

<div class="text-sm mt-4">

Jede Trainingsbestellung erhält ihre Betrugswahrscheinlichkeit von einem Modell, das sie nicht gesehen hat.

</div>

<!--
Code und Ausgabe aus dem Notebook analyse/betrug_vorhersage.ipynb. Screenshots davon stehen im Anhang der Ausarbeitung.
Schwelle mit dem besten F1: 0,12. Anschaulich: markiert wird, was das Modell für mindestens doppelt so riskant hält wie den Durchschnitt von 5,8 %.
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
nein    17754            2;nein;0,0263
ja       2246            7;nein;0,0826
Anteil 'ja': 11.23%      11;ja;0,1298
```

<!--
Training auf allen 30.000 Trainingsdaten, dann Vorhersage für die 20.000 neuen Bestellungen. 2.246-mal „ja“.
Rechts in der Ausgabe die ersten Zeilen der Ergebnisdatei.
Falls gewünscht, kann das Notebook live gezeigt werden.
-->

---

# Teil d: Ergebnis

<div class="grid grid-cols-2 gap-8 items-center">
<div>

Von 20.000 neuen Bestellungen:

- **2.246 „ja“** (11,2 %)
- 17.754 „nein“ (88,8 %)

**Erwartung laut Testdaten**

- etwa jede fünfte Meldung ist echter Betrug
- rund 40 % aller Betrugsfälle werden erfasst

**Abgabe:** `Klassifizierungsdaten_Vorhersage.csv` mit BESTELLIDENT, TARGET_BETRUG und Score

</div>
<Bild name="d_score_verteilung" class="w-full" />
</div>

<!--
Der Anteil von 11,2 % liegt bewusst über der Betrugsquote von 5,8 %: Wir nehmen Fehlalarme in Kauf, um mehr Betrug zu finden.
Der Score ist die geschätzte Betrugswahrscheinlichkeit. Der Händler kann damit nach Risiko priorisieren.
-->

---

# Fazit

- **a)** Nur 5,8 % Betrug: Accuracy ist unbrauchbar, Verfahren sagen sonst immer „nein“
- **b)** ANUMMER-Spalten sind ein breit abgelegter Warenkorb. Umgeformt in lange Form und Warenkorb-Merkmale, Zusatznutzen klein
- **c)** Ohne Gegenmaßnahme praktisch 0 % Recall. Mit angepasstem Schwellenwert 35 bis 40 % Recall bei rund 20 % Precision. Klassenausgleich bringt darüber hinaus nichts
- **d)** Random Forest mit Schwellenwert 0,12 gewählt, 2.246 von 20.000 Bestellungen als Betrug markiert

<div class="mt-6 kasten">

**Einsatz als Vorfilter:** Ein Neuntel der Bestellungen enthält rund 40 % der Betrugsfälle. Für diese nur sichere Zahlungsarten anbieten oder manuell prüfen.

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
- Warum Python statt KNIME? Werkzeug war frei; Umformung und Verbesserungsmaßnahmen ließen sich so sauber umsetzen und reproduzieren.
- Warum F1 für den Schwellenwert? Keine Kostenangaben in der Aufgabe.
- Warum nur 20 % Precision? Die Attribute enthalten wenig Signal; drei Verfahren kommen auf dieselbe Grenze.
- Warum kein Entscheidungsbaum? Der Random Forest besteht aus 300 Entscheidungsbäumen; ein einzelner Baum als Beispiel ist in der Ausarbeitung abgebildet.
- Warum hilft der Klassenausgleich nicht? Er ändert die Rangfolge der Bestellungen kaum, nur die Höhe der Wahrscheinlichkeiten. Dasselbe erreicht der Schwellenwert.
- Was ist class_weight? Fehler bei Betrugsfällen werden beim Training rund 16-fach gewichtet.
-->
