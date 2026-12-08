---
theme: default
title: Betrugserkennung und selbstlernendes Tic-Tac-Toe
info: Projekte und Fallstudien in der Wirtschaftsinformatik – Teil I Data Mining, Teil II Bestärkendes Lernen
colorSchema: auto
aspectRatio: 16/9
transition: slide-left
fonts:
  provider: none
  sans: Helvetica Neue, Helvetica, Arial, sans-serif
  mono: Menlo, Consolas, monospace
layout: cover
class: text-center
---

<div v-motion :initial="{ y: 30, opacity: 0 }" :enter="{ y: 0, opacity: 1, transition: { duration: 700 } }">

# Maschinelles Lernen in zwei Aufgaben

Teil I: Betrugserkennung im Online-Handel · Teil II: Ein selbstlernender Tic-Tac-Toe-Spieler

</div>

<div class="mt-10 text-sm opacity-80" v-motion :initial="{ opacity: 0 }" :enter="{ opacity: 0.8, transition: { delay: 600, duration: 700 } }">

Projekte und Fallstudien in der Wirtschaftsinformatik · Prof. Dr. Jürgen Priemer

Jan Osing · Henning Franzen · Jonas Schierhold

11.12.2026

</div>

<!--
HENNING (Folien 1–4, ca. 2 Minuten; Folien 16–17 folgen später)

[20 s] Begrüßung, Gruppe vorstellen. Wir zeigen zwei Aufgaben: erst überwachtes Lernen an echten Bestelldaten, dann bestärkendes Lernen an einem Spiel.
-->

---

# Agenda

<div class="grid grid-cols-2 gap-10">
<div>

### Teil I: Data Mining

1. Problemstellung und Daten
2. **a)** Das Zielattribut
3. **b)** Die Spalten ANUMMER_01 bis _10
4. **c)** Drei Verfahren und ihre Verbesserung
5. **d)** Vorhersage für neue Bestellungen

</div>
<div>

### Teil II: Bestärkendes Lernen

6. Aufgabe und Größe des Problems
7. Reinforcement Learning in Kürze
8. Unsere Lösung: TD-Learning mit neuronalem Netz
9. Nachweis: Das Programm lernt
10. Probleme, Erweiterungen, Fazit

</div>
</div>

<!--
[20 s] Nur den Aufbau nennen: Teil I folgt den Teilaufgaben a bis d, Teil II der Gliederung der Ausarbeitung.
Henning führt in Teil I ein, Jan stellt die Ergebnisse von Teil I vor, Henning leitet Teil II ein, Jonas stellt die Lösung zu Teil II vor.
-->

---

# Teil I: Problemstellung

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

|                       | Zeilen | Zielattribut |
| --------------------- | -----: | ------------ |
| Trainingsdaten        | 30.000 | bekannt      |
| Klassifizierungsdaten | 20.000 | gesucht      |

43 Attribute je Bestellung: Kunde, Zahlung, Warenkorb, Prüfkennzeichen, Historie

**Vorgehen** nach CRISP-DM: Daten verstehen, aufbereiten, modellieren, bewerten, anwenden

</div>
</div>

<!--
[45 s] Die Daten stammen aus dem DATA-MINING-CUP 2005.
Die Gliederung folgt CRISP-DM und damit den Teilaufgaben a bis d.
-->

---

# Unser Werkzeug: Python und Jupyter Notebook

<div class="grid grid-cols-2 gap-10">
<div>

**Womit**

- **Python** mit pandas, scikit-learn und imbalanced-learn
- **Skripte** für Analyse und Training (Teile a bis c), ein Aufruf erzeugt alle Zahlen und Abbildungen neu
- **Jupyter Notebook** für Teil d: jeder Prozessschritt mit Code und Ausgabe

</div>
<div>

**Warum nicht KNIME?**

- **Umformung in Teil b:** die zehn ANUMMER-Spalten in eine lange Tabelle und in neue Merkmale umzubauen, ist in Code wenige Zeilen
- **Verbesserung in Teil c:** Schwellenwert per Kreuzvalidierung, Klassengewichte, Over- und Undersampling lassen sich frei kombinieren
- **Nachvollziehbar:** fester Zufallsstartwert, alles im Repository, jede Zahl der Ausarbeitung stammt aus einer Ergebnisdatei

</div>
</div>

<!--
[45 s] Die Aufgabe lässt das Werkzeug offen, in der Vorlesung wurde KNIME gezeigt. Wir haben vorher nachgefragt, Python und Jupyter Notebook sind in Ordnung.
Der Prozess, den man in KNIME als Knoten zusammenklickt, steht bei uns als Notebook: Daten laden, aufbereiten, Schwellenwert bestimmen, trainieren, vorhersagen. Screenshots davon sind im Anhang der Ausarbeitung.
Nachteil ehrlich nennen: kein grafischer Ablauf auf einen Blick. Dafür zeigen wir später ein Prozessdiagramm.

ÜBERGABE an Jan: „Was wir in den Daten gefunden haben, zeigt jetzt Jan.“
-->

---

# a) Das Zielattribut ist stark unausgewogen

<div class="grid grid-cols-2 gap-8 items-center">
<Bild name="a_klassenverteilung" class="h-80" />
<div>

- Nur **1.746 von 30.000** Bestellungen sind Betrug (5,8 %)
- Verhältnis rund **16 : 1**

**Warum erschwert das das Data Mining?**

- Wer immer „nein“ sagt, hat <span v-mark.underline.orange="1">**94,2 % Accuracy**</span> und findet keinen einzigen Betrug
- Lernverfahren minimieren die Gesamtfehler und bevorzugen die Mehrheitsklasse
- Wenige Beispiele für die interessante Klasse
- Kein einzelnes Merkmal trennt deutlich: Neukunden 8,1 % statt 3,5 %

</div>
</div>

<!--
JAN (Folien 5–15, ca. 10 Minuten)

[65 s] Das ist die zentrale Beobachtung von Teil I. Den Satz mit den 94,2 % betonen, er kommt gleich wieder. (Ein Klick unterstreicht ihn.)
Konsequenz: Accuracy ist hier das falsche Maß. Wir schauen auf Precision und Recall für die Klasse „ja“.
Es gibt Risikofaktoren (Neukunde, keine E-Mail, hohe Mahnstufe), aber selbst in auffälligen Gruppen sind über 75 % der Bestellungen regulär.
-->

---

# b) Die ANUMMER-Spalten sind der Warenkorb

<div class="grid grid-cols-2 gap-8 text-sm">
<div>

**Was steckt dahinter?**

Die Artikelnummern der bestellten Artikel. Eine 1:n-Beziehung (Bestellung zu Positionen), in eine Zeile gepresst.

**Warum ist das ungünstig?**

- Spaltenposition ist bedeutungslos
- **85,6 % der Zellen sind NULL**
- Nummern sind nominal, sehen aber wie Zahlen aus
- 560 Ausprägungen: Gefahr von Overfitting

</div>
<div>

**Unsere Umformung**

1. Lange Form: eine Zeile je Position (43.266 Positionen)
2. Warenkorb-Merkmale je Bestellung: Artikel je Warengruppe (1. Ziffer), Zahl der Warengruppen, doppelte Artikel
3. Betrugsquote je Artikel: getestet, bringt nichts

<Bild name="b_artikelnummern" class="h-44 mt-3" />

</div>
</div>

<div class="mt-3 kasten text-sm">

**Ergebnis:** Warengruppe 4 ist auffällig (7,3 % statt 4,9 bis 5,8 %) und wird von den Modellen genutzt. Eine zusätzliche Betrugsquote je Artikel verbessert die Vorhersage nicht.

</div>

<!--
[70 s] Derselbe Artikel steht mal in Spalte 01, mal in 03. Ein Lernverfahren sieht darin zehn verschiedene Attribute. Schon die zweite Spalte ist nur in 26 % der Zeilen belegt.
Die erste Ziffer als Warengruppe ist eine Annahme, wir haben keine Artikelstammdaten.
Die Betrugsquote je Artikel haben wir geprüft: AUC 0,751 ohne, 0,748 mit. Nur rund 77 Bestellungen je Artikel, das ist zu wenig.
-->

---

# c) Aufbereitung und Versuchsaufbau

<div class="grid grid-cols-2 gap-10">
<div>

**43 Spalten werden 61 Merkmale**

- ja/nein als 1 / 0, Kategorien als 0/1-Spalten
- Platzhalter-Datum 30.12.1899: Alter plus „fehlt“
- Warenkorb-Merkmale statt ANUMMER
- Schlüssel `BESTELLIDENT` entfernt

**Aufteilung (Holdout)**

- **20 % Test: 6.000 Bestellungen**, davon 349 Betrug
- Parameter und Schwellenwerte nur per Kreuzvalidierung auf den Trainingsdaten

</div>
<div>

**Drei Verfahren aus drei Familien**

<div class="text-sm">

| Verfahren              | gewählte Parameter           |
| ---------------------- | ---------------------------- |
| Logistische Regression | lineares Modell, C = 10      |
| Random Forest          | 300 Bäume, mind. 20 je Blatt |
| Neuronales Netz        | 16 Neuronen, α = 1           |

</div>

**Kennzahlen** (positiv = Betrug)

- Precision = TP / (TP + FP)
- Recall = TP / (TP + FN)
- Accuracy = (TP + TN) / alle

</div>
</div>

<!--
[60 s] Dieselben Aufbereitungsschritte laufen für Trainings- und Klassifizierungsdaten. Ersatzwerte werden nur aus den Trainingsdaten gelernt.
Precision: Wie viele unserer Betrugsmeldungen stimmen? Recall: Wie viele der echten Betrugsfälle finden wir?
Die Testdaten wurden nur für die Bewertung am Ende benutzt.
-->

---

# c) Stufe 1: Ohne Gegenmaßnahme kein Betrug erkannt

<Bild name="c_konfusion_1" class="h-80 mx-auto" />

<div v-click class="text-center mt-2">

Alle drei Verfahren sagen praktisch immer „nein“: **Accuracy 94,2 %, Recall höchstens 1,4 %**

</div>

<!--
[45 s] Erst das Bild wirken lassen, dann per Klick die Ergebniszeile.
[click] Das ist genau das triviale Modell aus Teil a. Die Beobachtung von dort bestätigt sich vollständig.
Die Modelle haben durchaus etwas gelernt, aber fast keine Bestellung kommt über 50 % Betrugswahrscheinlichkeit.
-->

---

# c) Verbesserung: zwei Ansatzpunkte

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

Wir testen **A allein** (Stufe 2), **B allein** (Stufe 3) und **beides zusammen** (Stufe 4). Zusätzlich als Vergleich das **Undersampling aus der Vorlesung** für alle drei Verfahren.

</div>

<!--
[50 s] Das beantwortet die Frage „Was können Sie zur Verbesserung tun?“, und wir haben es praktisch umgesetzt.
A ändert nur die Entscheidungsregel, B ändert das Training.
Beim neuronalen Netz haben wir zusätzlich SMOTE verglichen, es war etwas schlechter als einfaches Oversampling.
Undersampling: Im Training bleiben nur 40, 20 oder 10 % der regulären Bestellungen bzw. genau so viele wie Betrugsfälle. So zeigt es die Vorlesung am Kreditkarten-Beispiel.
-->

---

# c) Stufe 2: Der Schwellenwert allein genügt

<Bild name="c_konfusion_2" class="h-80 mx-auto" />

<div v-click class="text-center mt-2">

Schwellen 0,12 bis 0,13 statt 0,5: **35 bis 40 % der Betrugsfälle erkannt, Precision rund 20 %**

</div>

<!--
[50 s] Dieselben Modelle wie in Stufe 1, nur die Schwelle ist anders.
[click] Ergebniszeile einblenden.
Random Forest: 679 Meldungen, davon 140 echter Betrug.
-->

---

# c) Stufen 3 und 4: Der Ausgleich bringt nichts dazu

<Bild name="c_konfusion_4" class="h-60 mx-auto" />

<div class="grid grid-cols-3 gap-8 text-sm mt-3">
<div>

**Stufe 3: nur Ausgleich** (ohne Bild)

- Recall 44 bis 72 %, sehr viele Fehlalarme
- Accuracy **sinkt** auf 66 bis 85 %

</div>
<div>

**Stufe 4: Ausgleich + Schwelle** (Bild)

- Precision 19 bis 20 %, Recall 34 bis 42 %
- **praktisch dasselbe wie Stufe 2**

</div>
<div>

**Undersampling** (Vorlesung)

- 12 Varianten, **keine besser als Stufe 2**
- Trennschärfe sinkt: Trainingsdaten fehlen

</div>
</div>

<!--
[65 s] Stufe 3: Der Ausgleich allein überschießt. Logistische Regression: 2.195 Meldungen, davon 253 echter Betrug. Die Accuracy liegt weit unter den 94,2 % des trivialen Modells, obwohl das Modell nützlicher ist. Accuracy ist hier das falsche Maß.
Stufe 4: Die Schwellenwerte wandern nach oben (0,52 bis 0,68), das Ergebnis ist das von Stufe 2.
Undersampling: Bei Schwelle 0,5 hängt alles vom Anteil ab. Mit 40 % der regulären Bestellungen sagen die Modelle weiter fast immer „nein“, mit 10 % passt es, bei 1:1 überschießen sie. Der Anteil wirkt wie ein versteckter Schwellenwert. AUC des Random Forest: 0,751 ohne, 0,738 bei 1:1. F1 auf den Testdaten 0,228 bis 0,271, Stufe 2 hat 0,272.
-->

---

# c) Stellungnahme zu den Ergebnissen

<div class="grid grid-cols-2 gap-8 items-center">
<div>

- **Die Beobachtung aus a) war entscheidend:** ohne Gegenmaßnahme nutzlos trotz 94 % Accuracy
- **Der Schwellenwert ist der Hebel, nicht der Ausgleich:** Der Ausgleich verschiebt nur alle Wahrscheinlichkeiten nach oben, die Trennschärfe bleibt gleich
- **Nützlich, aber nicht perfekt:** Der Random Forest markiert 11,3 % der Bestellungen und findet darin 40 % der Betrugsfälle. Vier von fünf Meldungen sind Fehlalarme
- **Die Grenze liegt in den Daten:** drei verschiedene Verfahren, gleiche Trennschärfe (AUC 0,74)

</div>
<Bild name="c_precision_recall" class="w-full" />
</div>

<!--
[70 s] Das zweite Ergebnis hatten wir so nicht erwartet: Die Modelle der Stufe 1 ordnen die Bestellungen schon richtig nach Risiko. Im Bild liegen alle sechs Kurven fast aufeinander.
Kein Overfitting: Kreuzvalidierung und Test stimmen überein (F1 0,275 und 0,272).
Fachliche Konsequenz: Markierte Bestellungen nicht ablehnen, sondern nur sichere Zahlungsarten anbieten oder manuell prüfen. Dann ist ein Fehlalarm billig.
-->

---

# d) Wir wählen den Random Forest

| Kreuzvalidierung (Training) | F1 nur Schwelle |       AUC | F1 Ausgleich + Schwelle |   AUC |
| --------------------------- | --------------: | --------: | ----------------------: | ----: |
| Logistische Regression      |           0,273 |     0,751 |                   0,268 | 0,749 |
| **Random Forest**           |           0,275 |     0,751 |                   0,268 | 0,749 |
| Neuronales Netz             |           0,275 |     0,748 |                   0,273 | 0,744 |

- **Alle drei gleichwertig:** Unterschiede so klein wie die Schwankung durch den Zufallsstartwert
- **Regel:** unter gleichwertigen Varianten entscheidet die AUC; auch dort trennen nur 0,0004
- **Praktische Gründe:** keine Skalierung, kein Resampling, robuster als das neuronale Netz
- **Verbesserungsmaßnahme aus c):** der angepasste Schwellenwert

<!--
[55 s] Die Wahl wurde anhand der Kreuzvalidierung getroffen, nicht anhand der Testdaten. Sonst würden wir uns das Verfahren aussuchen, das zufällig auf diesen 6.000 Bestellungen am besten aussieht.
Ehrlich gesagt: Die Regel liefert eine eindeutige Entscheidung, aber keinen Beweis, dass der Random Forest besser ist. AUC 0,7509 gegen 0,7505 bei der logistischen Regression; über fünf Startwerte schwankt die AUC des Random Forest selbst zwischen 0,7503 und 0,7518. Die logistische Regression wäre genauso vertretbar gewesen.
Auf den Testdaten liegt dieselbe Variante ebenfalls vorn (F1 0,272), aber nur knapp. Das passt zur Wahl, war aber nicht ihr Grund.
-->

---

# d) Prozess und Ergebnis

<Bild name="d_prozess" class="h-60 mx-auto" />

<div class="grid grid-cols-3 gap-8 text-sm mt-4">
<div>

**Von 20.000 neuen Bestellungen**

- **2.246 „ja“** (11,2 %)
- 17.754 „nein“ (88,8 %)

</div>
<div>

**Erwartung laut Testdaten**

- etwa jede fünfte Meldung ist echter Betrug
- rund 40 % der Betrugsfälle erfasst

</div>
<div>

**Abgabe**

Ergebnisdatei mit Schlüssel, Vorhersage und Score

</div>
</div>

<!--
[55 s] Oben das Training auf allen 30.000 Trainingsdaten, unten die Anwendung. Die Aufbereitung ist in beiden Zeilen identisch. Der Schwellenwert wird wieder per Kreuzvalidierung bestimmt und ergibt erneut 0,12.
Umgesetzt als Jupyter Notebook; Code und Screenshots stehen in der Ausarbeitung.
Der Anteil von 11,2 % liegt bewusst über der Betrugsquote von 5,8 %: Wir nehmen Fehlalarme in Kauf, um mehr Betrug zu finden.
-->

---

# Fazit Teil I

- **a)** Nur 5,8 % Betrug: Accuracy ist unbrauchbar, Verfahren sagen sonst immer „nein“
- **b)** ANUMMER-Spalten sind ein breit abgelegter Warenkorb. Umgeformt in lange Form und Warenkorb-Merkmale; Betrugsquote je Artikel bringt nichts
- **c)** Mit angepasstem Schwellenwert 35 bis 40 % Recall bei rund 20 % Precision. Klassenausgleich bringt darüber hinaus nichts
- **d)** Random Forest mit Schwellenwert 0,12: 2.246 von 20.000 Bestellungen markiert

<div class="mt-6 kasten">

**Einsatz als Vorfilter:** Ein Neuntel der Bestellungen enthält rund 40 % der Betrugsfälle. Für diese nur sichere Zahlungsarten anbieten oder manuell prüfen.

</div>

<!--
[35 s] Schlusssatz Teil I: Das Modell ersetzt keine Prüfung, aber es sagt dem Händler, wo er zuerst hinschauen soll.

ÜBERGABE an Henning: „Teil II ist ganz anders, das stellt Henning vor.“
-->

---

# Teil II: Ein Programm soll Tic-Tac-Toe selbst lernen

<div class="grid grid-cols-2 gap-10">
<div>

**Vorgaben**

- Java, Schnittstelle `ILernenderSpieler` aus dem Rahmenprogramm
- Muss mit **X und mit O** spielen können
- Möglichst mit einem **neuronalen Netz**

**Das Programm weiß vorher nur**

- welche Züge erlaubt sind
- wann eine Partie endet und wie sie gewertet wird

**Verboten:** Spielbäume (Minimax, Alpha-Beta) und Strategieregeln

</div>
<div>

**Wie groß ist das Problem?**

<div class="text-sm">

|                                  |    Anzahl |
| -------------------------------- | --------: |
| Obere Schranke 3⁹                |    19.683 |
| Erreichbare Stellungen           | **5.478** |
| … bis auf Drehung und Spiegelung |       765 |
| Zu bewertende Stellungen         |     4.519 |
| Mögliche Partien                 |   255.168 |

</div>

Gezählt mit einem eigenen Programm. Bei fehlerfreiem Spiel endet jede Partie unentschieden.

</div>
</div>

<!--
HENNING (Folien 16–17, ca. 2:20 Minuten)

Überleitung: In Teil I gab es 30.000 Beispiele mit richtiger Antwort. In Teil II gibt es gar keine Beispiele.

[65 s] Verboten sind auch Regeln wie „besetze die Mitte“ oder „verhindere eine Dreierreihe“. Das muss das Programm selbst herausfinden.
3 hoch 9 zählt auch unmögliche Stellungen mit, zum Beispiel neun Kreuze.
Maßstab für einen guten Spieler: Er darf nie verlieren und muss Fehler des Gegners ausnutzen.
-->

---

# Reinforcement Learning in Kürze

<div class="grid grid-cols-2 gap-10">
<div>

**Lernen aus Erfahrung**

- Agent wählt im **Zustand** eine **Aktion**, die Umwelt antwortet mit neuem Zustand und **Belohnung**
- Bei Tic-Tac-Toe: Stellung, Zug, und erst am Ende +1 / 0 / −1
- Problem: Welcher frühere Zug war schuld?

**Lösung: eine Wertfunktion**

- V(s) schätzt, wie gut ein Zustand ist
- Auch Zwischenstellungen bekommen einen Wert

</div>
<div>

**TD-Learning**

<div class="kasten">

V(s) ← V(s) + α · [ r + γ · V(s′) − V(s) ]

</div>

- Die Schätzung wandert ein Stück in Richtung „Belohnung plus Wert des Nachfolgers“
- So läuft das Ergebnis der Partie Zug um Zug **rückwärts** zu den frühen Stellungen
- **Exploration:** mit Wahrscheinlichkeit ε ein zufälliger Zug, sonst der beste
- Lernpartner: das Programm selbst (Selbstspiel)

</div>
</div>

<!--
[75 s] Unterschied zu Teil I: keine Trainingsdaten mit richtigen Antworten, nur eine Belohnung am Ende.
α ist die Lernrate, γ der Diskontierungsfaktor. Tic-Tac-Toe endet nach höchstens neun Zügen, deshalb γ = 1.
Q-Learning macht dasselbe für Paare aus Zustand und Aktion. Für ein Brettspiel reicht die Bewertung von Stellungen, weil man genau weiß, welche Stellung nach dem eigenen Zug entsteht. Das ist auch der Vorschlag aus der Vorlesung.

ÜBERGABE an Jonas: „Wie wir das umgesetzt haben, zeigt Jonas.“
-->

---

# Tabelle oder neuronales Netz?

<div class="grid grid-cols-2 gap-10">
<div>

### Wertetabelle

- ein Eintrag je Stellung
- einfach und exakt
- wächst mit der Zahl der Zustände: Othello hätte rund 10²⁸ Einträge
- lernt nichts über Stellungen, die sie nie gesehen hat

</div>
<div>

### Neuronales Netz

- Eingabe: Stellung, Ausgabe: geschätzter Wert
- feste Zahl von Gewichten, kann verallgemeinern
- nur eine Näherung, braucht mehr Partien
- Zielwert der TD-Formel wird Soll-Ausgabe, Backpropagation passt die Gewichte an

</div>
</div>

<div class="mt-6 kasten text-sm">

**Sinnvoll ist ein Netz,** wenn der Zustandsraum für eine Tabelle zu groß ist oder ähnliche Zustände ähnliche Werte haben. Für Tic-Tac-Toe mit 4.519 Stellungen genügt streng genommen die Tabelle. Wir haben beides gebaut und verglichen.

</div>

<!--
JONAS (Folien 18–26, ca. 8 Minuten)

[60 s] Beispiele für Netze mit Reinforcement Learning: TD-Gammon (Backgammon), Atari-Spiele, AlphaZero.
Die Lernrate α aus der TD-Formel entfällt, weil das Netz selbst eine Lernrate hat.
Ehrlich sagen: Bei so einem kleinen Spiel ist das Netz nicht nötig. Es zeigt aber, wie der Ansatz bei größeren Spielen funktioniert, und die Aufgabe verlangt es.
-->

---

# Unsere Lösung im Überblick

<div class="klassen">
<div class="klasse fremd" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 200, duration: 450 } }"><b>ILernenderSpieler</b><span>Schnittstelle aus TicTacToe.jar</span></div>
<div class="pfeil" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 420, duration: 450 } }">wird erfüllt von</div>
<div class="klasse" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 640, duration: 450 } }"><b>Spieler</b><span>führt das Brett nach, berechnet Züge, startet das Training</span></div>
<div class="pfeil" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 860, duration: 450 } }">benutzt</div>
<div class="klasse kern" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 1080, duration: 450 } }"><b>TDLerner</b><span>der Lernprozess: Zugwahl und Lernpartien gegen sich selbst</span></div>
<div class="pfeil" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 1300, duration: 450 } }">benutzt</div>
<div class="klasse" v-motion :initial="{ x: -40, opacity: 0 }" :enter="{ x: 0, opacity: 1, transition: { delay: 1520, duration: 450 } }"><b>Bewertungsfunktion</b><span><b>NeuronalesNetz</b> (Lösung) oder Wertetabelle (Vergleich)</span></div>
</div>

<div class="grid grid-cols-2 gap-10 mt-6 text-sm">
<div>

- **Brett** enthält das gesamte Regelwissen: freie Felder, Sieg, volles Brett
- **Netz selbst geschrieben**, kein Framework: 27 Eingaben, 72 verdeckte Neuronen, 1 Ausgabe, 2.089 Gewichte

</div>
<div>

- Getrenntes Paket `auswertung`: Wettkampf, Training, Messungen. Der Spieler funktioniert ohne sie
- `new Spieler("Name")` lädt das fertig trainierte Netz

</div>
</div>

<!--
[55 s] Sechs Klassen. Der Kern ist der TDLerner, dort steckt die gesamte Lernlogik in eigenem Code.
Die Bewertungsfunktion ist austauschbar. Das hat uns später bei der Fehlersuche geholfen.
Speichern und Laden: Die Gewichte stehen in einer Textdatei, die neben der Klasse liegt.
-->

---

# Was das Netz bewertet und wie gezogen wird

<div class="grid grid-cols-2 gap-10">
<div class="text-sm">

**Eine Frage an das Netz**

Wie gut ist diese Stellung für den Spieler, der gerade gezogen hat? Antwort zwischen −1 und +1.

**Eingabe: „eigen“ und „gegnerisch“ statt X und O**

- je Feld drei Neuronen: eigener Stein, gegnerischer Stein, leer
- **dasselbe Netz spielt beide Farben**

**Zugwahl**

- jeden freien Zug probeweise setzen und bewerten
- Zug beendet die Partie: Wert steht fest (+1 Sieg, 0 Remis)
- sonst schätzt das Netz
- gespielt wird der beste Zug

</div>
<div>

**Beispiel: O ist am Zug**

<table class="brett">
<tbody>
<tr><td class="x">X</td><td class="x">X</td><td :class="$clicks >= 2 ? 'gut' : 'schlecht'"><span v-click="1">−0,06</span></td></tr>
<tr><td class="schlecht"><span v-click="1">−0,99</span></td><td class="o">O</td><td class="schlecht"><span v-click="1">−0,99</span></td></tr>
<tr><td class="schlecht"><span v-click="1">−1,00</span></td><td class="schlecht"><span v-click="1">−1,00</span></td><td class="schlecht"><span v-click="1">−0,99</span></td></tr>
</tbody>
</table>

<div v-click="2" class="text-sm mt-4">

Bewertung der sechs möglichen Züge durch das trainierte Netz. O blockiert die Reihe, obwohl **nirgends im Programm steht**, dass man eine Dreierreihe verhindern muss.

</div>

</div>
</div>

<!--
[65 s] Die Kodierung aus Sicht des Spielers ist der Trick, mit dem X und O ohne Zusatzaufwand funktionieren. Jede Lernpartie liefert außerdem Lernschritte für beide Seiten.
Wichtig für die Regel „keine Spielbäume“: Der Spieler bewertet nur die Stellungen, die er mit einem Zug herstellen kann. Was der Gegner antworten könnte, wird nicht durchgerechnet. Das steckt allein in der gelernten Bewertung.
Beispiel, zwei Klicks: Zuerst nur die Stellung zeigen und fragen, was O tun sollte.
[click] Die Bewertungen des Netzes für die sechs freien Felder.
[click] Nur der Zug oben rechts ist neutral, alle anderen gelten als verloren.
-->

---

# Der Lernprozess: Partien gegen sich selbst

```java {all|6|7-8|9-10|all}
public void spieleLernpartie() {
    Brett brett = new Brett();
    Brett vorherige = null;          // Stellung nach dem letzten Zug des Gegners
    int spieler = Brett.KREUZ;
    while (true) {
        int feld = besterZug(brett, spieler, true);      // setzt auch besterWert
        if (vorherige != null)                           // TD-Lernschritt
            bewertung.lerne(vorherige, -spieler, -diskont * besterWert);
        if (zufall.nextDouble() < epsilon)               // Exploration
            feld = zufaelligerZug(brett);
        brett.setze(feld, spieler);
        if (brett.hatGewonnen(spieler) || brett.istVoll()) break;
        vorherige = brett.kopie();
        spieler = -spieler;
    }
}
```

<div class="text-sm mt-3">

**Kernidee:** A hinterlässt eine Stellung, B findet seinen besten Zug mit Wert w. Was für B gut ist, ist für A schlecht: Die Stellung ist für A **−w** wert. · **ε = 0,5:** jeder zweite Zug im Training ist zufällig

</div>

<!--
[70 s] Das ist die ganze Lernlogik. Vier Klicks heben die Zeilen nacheinander hervor.
[click] Der Spieler am Zug sucht seinen besten Zug und merkt sich dessen Wert.
[click] Die Zeile mit „lerne“ ist die TD-Formel von vorhin, mit umgedrehtem Vorzeichen, weil abwechselnd zwei Gegner ziehen. Dieselbe Anpassung zeigt die Vorlesung am Nim-Spiel.
Kann B sofort gewinnen, ist w = 1 und die Stellung davor bekommt den Zielwert −1. So lernt das Netz zuerst, was eine verlorene Stellung ist, und danach, dass man blockieren muss.
[click] Exploration: Der Zielwert ist immer der beste Zug, auch wenn danach ein zufälliger gespielt wird. Die vielen Zufallszüge verfälschen die Werte deshalb nicht (Off-Policy, wie beim Q-Learning).
[click] Wieder der ganze Code: Kernidee unten vorlesen.
-->

---

# Nachweis: Das Programm lernt

<div class="grid grid-cols-5 gap-6 items-center">
<div class="col-span-3">
<Bild name="rl_lernkurve" class="w-full" />
</div>
<div class="col-span-2 text-sm">

**Niederlagen gegen einen Zufallsgegner**

| Lernpartien |     als X |     als O |
| ----------: | --------: | --------: |
|           0 |    13,4 % |    40,9 % |
|     200.000 |     0,0 % |     0,5 % |
|   1.000.000 | **0,0 %** | **0,0 %** |

- fünf Zufallsstartwerte, je 5.000 Partien als X und als O
- Wettkampf wie im Rahmenprogramm (2.000 Partien): Niederlagen von **827 auf 6**
- 1 Mio. Lernpartien dauern rund eine Minute

</div>
</div>

<!--
[65 s] Durchgezogen das Netz, gestrichelt die Wertetabelle.
Der untrainierte Spieler ist als X schon recht gut, weil er einen Zug, der sofort gewinnt, an den Regeln erkennt. Blocken muss er lernen, deshalb die 41 % Niederlagen als O.
Die Tabelle lernt deutlich schneller. Das Netz braucht 25- bis 50-mal so viele Partien.
-->

---

# Kann der Spieler noch verlieren?

<div class="grid grid-cols-5 gap-6 items-center">
<div class="col-span-3">
<Bild name="rl_verlustfolgen" class="w-full" />
</div>
<div class="col-span-2 text-sm">

Ein Zufallsgegner findet Fehler nur mit Glück. Deshalb ein **Prüfprogramm**: der fertige Spieler gegen **jede mögliche Zugfolge** eines Gegners.

| Lernpartien | Zugfolgen mit Niederlage (Mittel) |
| ----------: | -------------------------------: |
|           0 |                      367 |
|     200.000 |                      4,4 |
|   1.000.000 | <span v-mark.circle.orange="1">**0**</span> |

<div v-click="1">

Nach 1 Mio. Partien sind **alle fünf Läufe unschlagbar,** mit X und mit O. Das gilt auch für das ausgelieferte Netz.

</div>

</div>
</div>

<!--
[55 s] Das Prüfprogramm ist ein reines Messwerkzeug in einem eigenen Paket. Der Spieler benutzt es weder beim Lernen noch beim Spielen.
[click] Die Null wird eingekreist, der Schlusssatz erscheint.
Ausgeliefertes Netz: als X 94 mögliche Partien, 89 Siege, 5 Remis. Als O 473 Partien, 372 Siege, 101 Remis. Keine Niederlage.
Die Wertetabelle ist schon nach 20.000 Partien unschlagbar.
-->

---

# Probleme und Erweiterungen

<div class="grid grid-cols-2 gap-10">
<div>

### Festgestellte Probleme

- **Zu wenig Exploration:** Mit ε = 0,1 blieb der Spieler schwach, egal wie groß das Netz war. Er kannte nur Stellungen aus dem eigenen, guten Spiel
- **Das Netz lernt langsam und unruhig:** 25- bis 50-mal so viele Partien wie die Tabelle
- **200.000 Lernpartien** reichen für einen sehr guten, noch nicht für einen unschlagbaren Spieler
- **Zufallsgegner ist ein schwacher Maßstab**

</div>
<div>

### Mögliche Erweiterungen

- **Symmetrien nutzen:** 765 statt 5.478 Stellungen
- **Lernbeispiele wiederverwenden** (Experience Replay)
- **ε und Lernrate** im Verlauf senken
- **Q-Learning-Netz** mit neun Ausgängen
- **Größere Spiele:** Vier gewinnt, Othello. Dort ist keine Tabelle mehr möglich, der Lernprozess bliebe derselbe

</div>
</div>

<!--
[55 s] Die Wertetabelle war unsere Gegenprobe: Mit ihr wird derselbe Lernprozess schnell unschlagbar. Der Lernprozess ist also richtig, die Schwierigkeit liegt bei Exploration und Netz.
Parameter (72 Neuronen, ε = 0,5, Lernrate 0,01): Dazu gibt es eine kleine Versuchsreihe in der Ausarbeitung. Sie zeigt, dass unsere Einstellung funktioniert, nicht dass sie die beste ist: ε = 0,3 und 144 Neuronen waren nach 200.000 Partien etwas besser.
-->

---

# Gesamtfazit

<div class="grid grid-cols-2 gap-10">
<div>

### Teil I: Überwachtes Lernen

- 30.000 Beispiele mit bekannter Antwort
- Die Daten setzen die Grenze: drei Verfahren, gleiche Trennschärfe
- Entscheidend war das **richtige Maß** und der **Schwellenwert**, nicht das Verfahren

</div>
<div>

### Teil II: Bestärkendes Lernen

- Keine Beispiele, nur Regeln und das Ergebnis der Partie
- Aus Partien gegen sich selbst zum **unschlagbaren Spieler**
- Wichtigster Parameter war die **Exploration**: mit ε&nbsp;=&nbsp;0,1 half auch ein großes Netz nicht

</div>
</div>

<div v-click class="mt-8 kasten">

**Gemeinsame Erfahrung:** Ein einfacher Vergleich (triviales Modell, Wertetabelle) und eine ehrliche Messung haben uns mehr geholfen als ein aufwendigeres Verfahren.

</div>

<!--
[40 s] Beide Teile in je einem Satz zusammenfassen, dann per Klick die gemeinsame Erfahrung.
[click]
In Teil I war das triviale Modell „immer nein“ der Maßstab, in Teil II die Wertetabelle.
-->

---

<div class="h-full flex flex-col items-center justify-center text-center">

# Vielen Dank

Fragen?

<div class="text-sm opacity-70 mt-8">

Code, Ergebnisdateien und beide Ausarbeitungen liegen im GitHub-Repository

[github.com/JanUwU42/uni-machine-learning](https://github.com/JanUwU42/uni-machine-learning)

</div>

</div>

<!--
Mögliche Fragen zu Teil I (Jan):
- Warum F1 für den Schwellenwert? Keine Kostenangaben in der Aufgabe.
- Warum nur 20 % Precision? Die Attribute enthalten wenig Signal; drei Verfahren kommen auf dieselbe Grenze.
- Warum kein Entscheidungsbaum? Der Random Forest besteht aus 300 Entscheidungsbäumen; ein einzelner Baum als Beispiel ist in der Ausarbeitung abgebildet.
- Warum kein Undersampling wie in der Vorlesung? Haben wir für alle drei Verfahren getestet (40, 20, 10 %, 1:1). Es bringt keinen Vorteil gegenüber dem Schwellenwert, bei 10 % und 1:1 sinkt die Trennschärfe. Einschränkung: Die Parameter der Verfahren haben wir für die kleineren Datenmengen nicht neu gewählt.
- Warum hilft der Klassenausgleich nicht? Er ändert die Rangfolge der Bestellungen kaum, nur die Höhe der Wahrscheinlichkeiten. Dasselbe erreicht der Schwellenwert.

Mögliche Fragen zu Teil II (Jonas, Henning):
- Ist das Bewerten aller Züge nicht doch ein Spielbaum? Nein. Bewertet werden nur die Stellungen nach einem eigenen Zug, es wird keine Antwort des Gegners durchgerechnet. So beschreibt es auch die Vorlesung für das TD-Netz.
- Benutzt der Spieler das Prüfprogramm? Nein, es ist ein Messwerkzeug im Paket auswertung.
- Warum ε = 0,5, so hoch? Ein Gegner macht Züge, die das Programm selbst nie machen würde. Auch diese Stellungen müssen bewertet werden. Im Spiel selbst gibt es keinen Zufall. Optimal ist 0,5 nicht unbedingt: In der Versuchsreihe war ε = 0,3 nach 200.000 Partien etwas besser (1,3 statt 5,7 Zugfolgen mit Niederlage).
- Ist das Maximum im Lernziel nicht Minimax? Nein. Es ist das Maximum aus der Q-Learning-Formel über die Züge, die mit genau einem Zug erreichbar sind. Es wird nichts durchsucht.
- Warum Random Forest und nicht logistische Regression? Beide sind gleichwertig. Die Regel (AUC) gibt formal den Ausschlag, der Unterschied ist aber kleiner als die Zufallsschwankung. Gewählt aus praktischen Gründen.
- Warum gewinnt der untrainierte Spieler schon oft? Vermutlich, weil er einen Zug, der sofort gewinnt, an den Regeln erkennt (je nach Startwert 60 bis 95 % Siege als X). Zwei zufällige Spieler: X gewinnt 58,5 %.
- Warum kein Framework wie Neuroph? Das Netz ist klein, rund 130 Zeilen eigener Code, und so steckt die gesamte Logik im eigenen Programm.
- Wie lange dauert das Training? 200.000 Partien rund 15 Sekunden, eine Million rund eine Minute.
-->
