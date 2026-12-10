# Sprechtext zur Präsentation

Maschinelles Lernen in zwei Aufgaben · 11.12.2026 · Jan Osing, Henning Franzen, Jonas Schierhold

Der Text ist zum wörtlichen Vorlesen geschrieben. **[Klick]** bedeutet: einmal weiterklicken, die
Folie blendet dann etwas ein, ohne zu wechseln. Die Zeit hinter jeder Folie ist das Budget; alle
zusammen ergeben vorgelesen rund 23 Minuten bei ruhigem Sprechtempo (130 Wörter pro Minute).

| Wer | Folien | Zeit |
|---|---|---|
| Henning | 1–4 | ca. 2 Minuten |
| Jan | 5–15 | ca. 10 Minuten |
| Henning | 16–17 | ca. 2:20 Minuten |
| Jonas | 18–26 | ca. 8 Minuten |

---

## Folie 1: Titel

**Henning** · 20 s

Guten Tag zusammen. Wir sind Jan Osing, Jonas Schierhold und ich bin Henning Franzen. Wir stellen
Ihnen heute zwei Aufgaben zum maschinellen Lernen vor: zuerst die Betrugserkennung in einem
Online-Shop, das ist überwachtes Lernen an echten Bestelldaten. Danach einen Tic-Tac-Toe-Spieler,
der sich das Spiel selbst beibringt, also bestärkendes Lernen.

## Folie 2: Agenda

**Henning** · 20 s

Teil I folgt den Teilaufgaben a bis d. Teil II geht von der Aufgabe über die Theorie und unsere
Lösung bis zum Nachweis, dass das Programm lernt. Ich führe kurz in Teil I ein, Jan zeigt die Ergebnisse, danach leite ich
Teil II ein, und Jonas stellt unsere Lösung vor.

## Folie 3: Teil I: Problemstellung

**Henning** · 45 s

Die Ausgangslage: Ein Online-Händler liefert seine Ware aus, bevor das Geld da ist, zum Beispiel
auf Rechnung oder per Lastschrift. Ein Teil dieser Bestellungen wird nie bezahlt. Die Frage ist
also: Welche Bestellung ist Betrug?

Fachlich ist das eine binäre Klassifikation. Das Zielattribut heißt TARGET_BETRUG und hat die Werte
ja und nein. Wir haben 30.000 Trainingsdaten, bei denen die Antwort bekannt ist, und 20.000
Bestellungen, für die wir sie vorhersagen sollen. Jede Bestellung hat 43 Attribute, zum Beispiel
zum Kunden, zur Zahlung und zum Warenkorb. Die Daten stammen aus dem Data-Mining-Cup 2005.
Vorgegangen sind wir nach CRISP-DM, das entspricht den Teilaufgaben a bis d.

## Folie 4: Unser Werkzeug: Python und Jupyter Notebook

**Henning** · 45 s

Die Aufgabe lässt das Werkzeug offen. In der Vorlesung wurde KNIME gezeigt, wir haben mit Python
gearbeitet und das vorher mit Ihnen abgestimmt. Die Analyse und das Training laufen als Skripte:
Ein Aufruf erzeugt alle Zahlen und Abbildungen neu. Für Teil d gibt es ein Jupyter Notebook, in dem
jeder Prozessschritt mit Code und Ausgabe steht.

Warum nicht KNIME? Die Umformung der Artikelspalten ist in Code nur wenige Zeilen lang, und die
Verbesserungsmaßnahmen lassen sich frei kombinieren. Außerdem stammt jede Zahl der Ausarbeitung
aus einer Ergebnisdatei. Der Nachteil: Man sieht den Ablauf nicht als Grafik. Dafür zeigen wir
später ein Prozessdiagramm.

Was wir in den Daten gefunden haben, zeigt jetzt Jan.

## Folie 5: a) Das Zielattribut ist stark unausgewogen

**Jan** · 65 s

Wir beginnen mit Teilaufgabe a, dem Zielattribut. Von den 30.000 Trainingsbestellungen sind nur
1.746 Betrug. Das sind 5,8 Prozent, ein Verhältnis von rund 16 zu 1.

Warum erschwert das das Data Mining? Ein Modell, das einfach immer „nein“ sagt, hat 94,2 Prozent
Accuracy **[Klick]** und findet trotzdem keinen einzigen Betrug. Diese Zahl bitte merken, sie kommt
gleich wieder.

Lernverfahren wollen insgesamt möglichst wenige Fehler machen und bevorzugen deshalb die große
Klasse. Für die Klasse, die uns eigentlich interessiert, gibt es nur wenige Beispiele. Und es gibt
kein einzelnes Merkmal, das klar trennt: Neukunden haben zwar eine Betrugsquote von 8,1 statt
3,5 Prozent, aber auch dort sind die allermeisten Bestellungen in Ordnung.

Die Konsequenz für alles Weitere: Accuracy ist hier das falsche Maß. Wir schauen auf Precision und
Recall für die Klasse „ja“.

## Folie 6: b) Die ANUMMER-Spalten sind der Warenkorb

**Jan** · 70 s

In Teilaufgabe b geht es um die zehn Spalten ANUMMER 01 bis 10. Dahinter stecken die
Artikelnummern der bestellten Artikel, also der Warenkorb. Eigentlich ist das eine
Eins-zu-n-Beziehung zwischen Bestellung und Positionen, die hier in eine einzige Zeile gepresst
wurde.

Ungünstig ist das aus mehreren Gründen. Die Spaltenposition hat keine Bedeutung: Derselbe Artikel
steht mal in Spalte 1, mal in Spalte 3. 85,6 Prozent der Zellen sind leer. Und die Nummern sehen
aus wie Zahlen, sind aber nur Namen, mit 560 verschiedenen Werten.

Wir haben die Spalten deshalb umgeformt: zuerst in eine lange Tabelle mit einer Zeile je Position,
und daraus Merkmale je Bestellung, zum Beispiel die Zahl der Artikel je Warengruppe. Als
Warengruppe nehmen wir die erste Ziffer der Artikelnummer, das ist eine Annahme.

Das Ergebnis: Warengruppe 4 fällt mit 7,3 Prozent Betrug auf, und die Modelle nutzen das. Eine
eigene Betrugsquote je Artikel haben wir auch getestet, sie verbessert die Vorhersage nicht.

## Folie 7: c) Aufbereitung und Versuchsaufbau

**Jan** · 60 s

Für Teilaufgabe c haben wir die Daten aufbereitet. Aus 43 Spalten werden 61 Merkmale: Ja-nein-Werte
werden zu 1 und 0, Kategorien zu eigenen Spalten, und der Warenkorb ersetzt die ANUMMER-Spalten.
Den Schlüssel BESTELLIDENT haben wir entfernt.

Wie verlangt halten wir 20 Prozent als Testdaten zurück. Das sind 6.000 Bestellungen, darunter
349 Betrugsfälle. Wichtig: Alle Parameter und Schwellenwerte bestimmen wir nur per Kreuzvalidierung
auf den Trainingsdaten. Die Testdaten benutzen wir erst ganz am Ende für die Bewertung.

Wir vergleichen drei Verfahren aus drei Familien: die logistische Regression als lineares Modell,
den Random Forest mit 300 Bäumen und ein neuronales Netz.

Zu den Kennzahlen: Precision sagt, wie viele unserer Betrugsmeldungen stimmen. Recall sagt, wie
viele der echten Betrugsfälle wir finden.

## Folie 8: c) Stufe 1: Ohne Gegenmaßnahme kein Betrug erkannt

**Jan** · 45 s

Das sind die drei Konfusionsmatrizen der ersten Stufe, also der Verfahren ohne jede Gegenmaßnahme.
Fast alles steht in der linken Spalte: vorhergesagt „nein“.

**[Klick]** Alle drei Verfahren sagen praktisch immer „nein“. Die Accuracy liegt bei 94,2 Prozent,
der Recall bei höchstens 1,4 Prozent. Das ist genau das triviale Modell aus Teilaufgabe a, die
Beobachtung von dort bestätigt sich vollständig.

Die Modelle haben dabei durchaus etwas gelernt. Es kommt nur fast keine Bestellung über 50 Prozent
Betrugswahrscheinlichkeit, und erst ab dort sagt ein Modell normalerweise „ja“.

## Folie 9: c) Verbesserung: zwei Ansatzpunkte

**Jan** · 50 s

Was kann man dagegen tun? Wir haben zwei Ansatzpunkte umgesetzt.

Ansatz A: den Schwellenwert anpassen. Das Modell bleibt unverändert. Wir sagen nur nicht erst ab
50 Prozent „Betrug“, sondern ab der Schwelle, die in der Kreuzvalidierung den besten F1-Score
liefert.

Ansatz B: die Klassen schon beim Training ausgleichen. Bei der Regression und beim Random Forest
über Klassengewichte, ein Betrugsfall zählt dann rund 16-mal so viel. Beim neuronalen Netz über
Oversampling, also das Vervielfachen der Betrugsfälle im Trainingsanteil.

Wir testen A allein, das ist Stufe 2, B allein, das ist Stufe 3, und beides zusammen als Stufe 4.
Zusätzlich haben wir das Undersampling aus der Vorlesung für alle drei Verfahren nachvollzogen.

## Folie 10: c) Stufe 2: Der Schwellenwert allein genügt

**Jan** · 50 s

Hier sind dieselben drei Modelle wie eben. Geändert hat sich nur die Schwelle: Sie liegt jetzt bei
0,12 bis 0,13 statt bei 0,5. Die rechte Spalte der Matrizen ist jetzt gefüllt.

**[Klick]** Damit erkennen die Verfahren 35 bis 40 Prozent der Betrugsfälle, bei einer Precision
von rund 20 Prozent. Am Beispiel des Random Forest: Er meldet 679 Bestellungen, und 140 davon sind
tatsächlich Betrug.

Das ist kein perfektes Ergebnis, aber ein großer Schritt gegenüber Stufe 1, und das ganz ohne
Eingriff ins Training.

## Folie 11: c) Stufen 3 und 4: Der Ausgleich bringt nichts dazu

**Jan** · 65 s

Jetzt zum Klassenausgleich. In Stufe 3, also nur mit Ausgleich, schießen die Modelle über das Ziel
hinaus. Der Recall steigt auf 44 bis 72 Prozent, aber es gibt sehr viele Fehlalarme. Die Accuracy
sinkt auf 66 bis 85 Prozent und liegt damit weit unter dem trivialen Modell, obwohl die Modelle
nützlicher sind. Das zeigt noch einmal, dass die Accuracy hier das falsche Maß ist.

In Stufe 4 passen wir zusätzlich den Schwellenwert an, das sehen Sie im Bild. Die Precision liegt
bei 19 bis 20 Prozent, der Recall bei 34 bis 42 Prozent. Das ist praktisch dasselbe Ergebnis wie in
Stufe 2.

Das Undersampling aus der Vorlesung haben wir in zwölf Varianten gerechnet. Keine davon ist besser
als Stufe 2. Lässt man sehr viele reguläre Bestellungen weg, wird die Trennschärfe sogar etwas
schlechter. Wir vermuten, dass dem Modell dann Lernmaterial fehlt. Der Ausgleich bringt also in
keiner Form etwas dazu.

## Folie 12: c) Stellungnahme zu den Ergebnissen

**Jan** · 70 s

Unsere Stellungnahme in vier Punkten.

Erstens: Die Beobachtung aus Teilaufgabe a war entscheidend. Ohne Gegenmaßnahme sind alle drei
Modelle nutzlos, trotz 94 Prozent Accuracy.

Zweitens, und das hatten wir so nicht erwartet: Der Hebel ist der Schwellenwert, nicht der
Ausgleich. Die Modelle ordnen die Bestellungen schon in Stufe 1 richtig nach Risiko. Der Ausgleich
schiebt nur alle Wahrscheinlichkeiten nach oben. Im Bild rechts liegen deshalb alle sechs Kurven
fast aufeinander.

Drittens: Das Modell ist nützlich, aber nicht perfekt. Der Random Forest markiert gut 11 Prozent
der Bestellungen und findet darin 40 Prozent der Betrugsfälle. Vier von fünf Meldungen sind aber
Fehlalarme.

Viertens: Die Grenze liegt in den Daten, nicht im Verfahren. Drei sehr verschiedene Verfahren
kommen auf dieselbe Trennschärfe.

Für den Händler heißt das: Markierte Bestellungen sollte er nicht ablehnen, sondern dort nur
sichere Zahlungsarten anbieten oder sie von Hand prüfen. Dann kostet ein Fehlalarm wenig.

## Folie 13: d) Wir wählen den Random Forest

**Jan** · 55 s

In Teilaufgabe d sollen wir das beste Verfahren wählen. Die Tabelle zeigt die Werte aus der
Kreuzvalidierung. Wir haben bewusst nicht anhand der Testdaten gewählt, sonst hätten wir uns das
Verfahren ausgesucht, das zufällig auf diesen 6.000 Bestellungen am besten aussieht.

Man sieht: Die drei Verfahren sind gleichwertig. Die Unterschiede im F1-Score sind so klein wie die
Schwankung, die schon ein anderer Zufallsstartwert auslöst. Unsere Regel war: Unter gleichwertigen
Varianten entscheidet die AUC. Danach liegt der Random Forest vorn, aber ehrlich gesagt erst in der
vierten Nachkommastelle. Die logistische Regression wäre genauso vertretbar gewesen.

Für den Random Forest sprechen praktische Gründe: Er braucht keine Skalierung und kein Resampling
und ist robuster als das neuronale Netz. Die Verbesserungsmaßnahme aus c, die wir übernehmen, ist
der angepasste Schwellenwert.

## Folie 14: d) Prozess und Ergebnis

**Jan** · 55 s

Das ist unser Prozess für Teil d. In der oberen Zeile das Training auf allen 30.000
Trainingsdaten, in der unteren die Anwendung auf die neuen Bestellungen. Die Aufbereitung ist in
beiden Zeilen dieselbe. Den Schwellenwert bestimmen wir wieder per Kreuzvalidierung, und er ergibt
erneut 0,12. Umgesetzt ist das als Jupyter Notebook, Code und Screenshots stehen in der
Ausarbeitung.

Das Ergebnis: Von den 20.000 neuen Bestellungen stuft das Modell 2.246 als Betrug ein, das sind
11,2 Prozent. Das liegt bewusst über der tatsächlichen Betrugsquote von 5,8 Prozent, denn wir
nehmen Fehlalarme in Kauf, um mehr Betrug zu finden. Nach den Testdaten erwarten wir, dass etwa
jede fünfte Meldung echter Betrug ist und dass wir rund 40 Prozent der Betrugsfälle erfassen.
Abgegeben wird eine Datei mit Schlüssel, Vorhersage und Score.

## Folie 15: Fazit Teil I

**Jan** · 35 s

Das Fazit zu Teil I. Nur 5,8 Prozent der Bestellungen sind Betrug, deshalb ist die Accuracy
unbrauchbar. Die ANUMMER-Spalten sind ein breit abgelegter Warenkorb, den wir umgeformt haben. Mit
angepasstem Schwellenwert finden wir 35 bis 40 Prozent der Betrugsfälle bei rund 20 Prozent
Precision, und der Klassenausgleich bringt darüber hinaus nichts. Gewählt haben wir den Random
Forest mit Schwellenwert 0,12.

Das Modell ersetzt keine Prüfung, aber es sagt dem Händler, wo er zuerst hinschauen soll.

Teil II ist ganz anders, das stellt Henning vor.

## Folie 16: Teil II: Ein Programm soll Tic-Tac-Toe selbst lernen

**Henning** · 65 s

In Teil I hatten wir 30.000 Beispiele mit der richtigen Antwort. In Teil II gibt es gar keine
Beispiele. Ein Programm soll Tic-Tac-Toe lernen, und zwar von selbst.

Die Vorgaben: Java, die Schnittstelle aus dem Rahmenprogramm, spielen mit X und mit O, und
möglichst ein neuronales Netz. Vorher weiß das Programm nur zwei Dinge: welche Züge erlaubt sind, und wann eine Partie
endet und wie sie gewertet wird. Verboten sind Spielbäume wie Minimax und auch Strategieregeln wie
„besetze die Mitte“ oder „verhindere eine Dreierreihe“. Das muss das Programm selbst herausfinden.

Wie groß ist das Problem? Wir haben mit einem eigenen Programm gezählt: Es gibt 5.478 erreichbare
Stellungen, und 4.519 davon muss der Spieler bewerten können. Wenn beide Seiten fehlerfrei
spielen, endet jede Partie unentschieden. Ein guter Spieler darf deshalb nie verlieren und muss
Fehler des Gegners ausnutzen.

## Folie 17: Reinforcement Learning in Kürze

**Henning** · 75 s

Kurz zur Theorie. Beim bestärkenden Lernen wählt ein Agent in einem Zustand eine Aktion, und die
Umwelt antwortet mit einem neuen Zustand und einer Belohnung. Bei Tic-Tac-Toe ist der Zustand die
Stellung und die Aktion der Zug. Eine Belohnung gibt es erst ganz am Ende: plus eins für einen
Sieg, null für ein Unentschieden, minus eins für eine Niederlage. Das Problem dabei: Welcher
frühere Zug war schuld am Ergebnis?

Die Lösung ist eine Wertfunktion. Sie schätzt für jeden Zustand, wie gut er ist. So bekommen auch
Zwischenstellungen einen Wert.

Gelernt wird diese Funktion mit TD-Learning, die Formel steht rechts. In Worten: Die Schätzung für
einen Zustand wandert ein Stück in Richtung „Belohnung plus Wert des Nachfolgers“. Alpha ist dabei
die Lernrate. So läuft das Ergebnis einer Partie Zug um Zug rückwärts zu den frühen Stellungen.

Zwei Dinge noch: Mit der Wahrscheinlichkeit Epsilon spielt das Programm einen zufälligen Zug statt
des besten, das nennt man Exploration. Und der Lernpartner ist das Programm selbst.

Wie wir das umgesetzt haben, zeigt Jonas.

## Folie 18: Tabelle oder neuronales Netz?

**Jonas** · 60 s

Die Wertfunktion muss man irgendwo speichern. Dafür gibt es zwei Möglichkeiten.

Die erste ist eine Tabelle mit einem Eintrag je Stellung. Das ist einfach und exakt. Die Tabelle
wächst aber mit der Zahl der Zustände, für Othello bräuchte man rund zehn hoch 28 Einträge. Und sie
weiß nichts über Stellungen, die sie nie gesehen hat.

Die zweite ist ein neuronales Netz. Es bekommt die Stellung als Eingabe und gibt den geschätzten
Wert aus. Es hat eine feste Zahl von Gewichten und kann verallgemeinern. Dafür ist es nur eine
Näherung und braucht mehr Partien. Der Zielwert aus der TD-Formel wird zur Soll-Ausgabe, und
Backpropagation passt die Gewichte an.

Sinnvoll ist ein Netz also, wenn der Zustandsraum für eine Tabelle zu groß ist. Ehrlich gesagt:
Für Tic-Tac-Toe würde die Tabelle genügen. Das Netz zeigt aber, wie der Ansatz bei größeren
Spielen funktioniert. Wir haben beides gebaut und verglichen.

## Folie 19: Unsere Lösung im Überblick

**Jonas** · 55 s

Das ist unsere Lösung im Überblick. Links die Schnittstelle aus dem Rahmenprogramm. Sie wird von
unserer Klasse Spieler erfüllt: Die führt das Brett nach, berechnet die Züge und startet das
Training. Der Kern ist der TDLerner. Dort steckt der gesamte Lernprozess, in eigenem Code. Er
benutzt eine Bewertungsfunktion, und die ist austauschbar: entweder das neuronale Netz, das ist
unsere Lösung, oder die Wertetabelle als Vergleich.

Das gesamte Regelwissen steckt in der Klasse Brett: freie Felder, Sieg und volles Brett. Das Netz
haben wir selbst geschrieben, ohne Framework. Es hat 27 Eingaben, 72 verdeckte Neuronen und eine
Ausgabe, zusammen 2.089 Gewichte.

Wettkampf, Training und Messungen liegen in einem getrennten Paket, der Spieler funktioniert ohne
sie. Und wer einen neuen Spieler erzeugt, bekommt direkt das fertig trainierte Netz.

## Folie 20: Was das Netz bewertet und wie gezogen wird

**Jonas** · 65 s

Das Netz beantwortet genau eine Frage: Wie gut ist diese Stellung für den Spieler, der gerade
gezogen hat? Die Antwort liegt zwischen minus eins und plus eins.

Bei der Eingabe unterscheiden wir nicht X und O, sondern „eigen“ und „gegnerisch“. Je Feld gibt es
drei Neuronen: eigener Stein, gegnerischer Stein, leer. Dadurch spielt dasselbe Netz beide Farben.

Die Zugwahl: Der Spieler setzt jeden freien Zug probeweise und bewertet die Stellung, die dabei
entsteht. Gespielt wird der beste Zug. Was der Gegner antworten könnte, wird nicht durchgerechnet.
Es gibt also keinen Spielbaum.

Ein Beispiel rechts: X hat zwei Steine in der oberen Reihe, O ist am Zug. **[Klick]** Das sind die
Bewertungen des trainierten Netzes für die sechs freien Felder. **[Klick]** Nur der Zug oben rechts
ist neutral, alle anderen gelten als verloren. O blockiert also die Reihe, obwohl nirgends im
Programm steht, dass man eine Dreierreihe verhindern muss.

## Folie 21: Der Lernprozess: Partien gegen sich selbst

**Jonas** · 70 s

Das ist die gesamte Lernlogik: eine Partie des Programms gegen sich selbst.

**[Klick]** Der Spieler, der am Zug ist, sucht seinen besten Zug und merkt sich dessen Wert.

**[Klick]** Dann kommt der Lernschritt, das ist die TD-Formel von vorhin. Die Idee: Spieler A hat
eine Stellung hinterlassen, Spieler B findet darin seinen besten Zug. Was für B gut ist, ist für A
schlecht. Deshalb bekommt die Stellung von A genau den umgekehrten Wert. Kann B sofort gewinnen, lernt das Netz: Die Stellung davor war
verloren. So lernt es mit der Zeit auch, dass man blockieren muss.

**[Klick]** Danach die Exploration: Mit der Wahrscheinlichkeit Epsilon wird statt des besten ein
zufälliger Zug gespielt. Bei uns ist Epsilon 0,5, im Training ist also jeder zweite Zug zufällig.
Gelernt wird trotzdem immer mit dem Wert des besten Zuges. Die Zufallszüge verfälschen die Werte
deshalb nicht.

**[Klick]** Danach wird der Zug gesetzt, und der andere Spieler ist an der Reihe, bis die Partie zu
Ende ist.

## Folie 22: Nachweis: Das Programm lernt

**Jonas** · 65 s

Lernt das Programm wirklich? Das Bild zeigt den Anteil der Niederlagen gegen einen Gegner, der
zufällig zieht. Durchgezogen ist das Netz, gestrichelt die Wertetabelle.

Ohne Training verliert unser Spieler mit X 13,4 Prozent der Partien und mit O 40,9 Prozent. Nach
200.000 Lernpartien sind es null und 0,5 Prozent. Nach einer Million Lernpartien verliert er keine
einzige Partie mehr. Gemessen haben wir das mit fünf verschiedenen Zufallsstartwerten und jeweils
5.000 Partien als X und als O.

Im Wettkampf wie im Rahmenprogramm sinkt die Zahl der Niederlagen von 827 auf 6. Das Training mit
einer Million Partien dauert rund eine Minute.

Zwei Beobachtungen: Der untrainierte Spieler ist mit X schon recht gut, vermutlich weil er einen
Zug, der sofort gewinnt, an den Regeln erkennt. Das Blocken muss er erst lernen. Und die Tabelle
lernt deutlich schneller, das Netz braucht 25- bis 50-mal so viele Partien.

## Folie 23: Kann der Spieler noch verlieren?

**Jonas** · 55 s

Ein Zufallsgegner findet Fehler nur mit Glück. Wir wollten deshalb genauer wissen, ob der Spieler
noch verlieren kann, und haben ein Prüfprogramm geschrieben. Es lässt den fertigen Spieler gegen
jede mögliche Zugfolge eines Gegners antreten und zählt die Zugfolgen, bei denen er verliert.

Ohne Training sind das im Mittel 367 Zugfolgen. Nach 200.000 Lernpartien noch 4,4. **[Klick]** Und
nach einer Million Lernpartien null. Alle fünf Läufe sind dann unschlagbar, mit X und mit O. Das
gilt auch für das Netz, das wir ausliefern. Die Wertetabelle ist das schon nach 20.000 Partien.

Wichtig ist uns: Das Prüfprogramm ist ein reines Messwerkzeug in einem eigenen Paket. Der Spieler
benutzt es weder beim Lernen noch beim Spielen.

## Folie 24: Probleme und Erweiterungen

**Jonas** · 55 s

Welche Probleme haben wir festgestellt? Das wichtigste war zu wenig Exploration. Mit Epsilon
gleich 0,1 blieb der Spieler schwach, egal wie groß das Netz war. Er kannte dann nur die Stellungen
aus seinem eigenen, guten Spiel. Zweitens lernt das Netz viel langsamer als die Tabelle: 200.000
Lernpartien reichen für einen sehr guten, aber noch nicht für einen unschlagbaren Spieler. Und
drittens ist der Zufallsgegner ein schwacher Maßstab, deshalb das Prüfprogramm.

Die Wertetabelle war dabei unsere Gegenprobe: Mit ihr wird derselbe Lernprozess schnell
unschlagbar. Der Lernprozess selbst ist also richtig.

Mögliche Erweiterungen: die Symmetrien des Bretts nutzen, dann bleiben 765 Stellungen. Oder
Epsilon und die Lernrate im Verlauf senken. Und man kann den Ansatz auf größere Spiele übertragen,
zum Beispiel Vier gewinnt. Dort ist keine Tabelle mehr möglich, der Lernprozess bliebe derselbe.

## Folie 25: Gesamtfazit

**Jonas** · 40 s

Unser Gesamtfazit. In Teil I hatten wir 30.000 Beispiele mit bekannter Antwort. Dort setzen die
Daten die Grenze, und entscheidend waren das richtige Maß und der Schwellenwert, nicht das
Verfahren.

In Teil II gab es keine Beispiele, nur die Regeln und das Ergebnis der Partie. Aus Partien gegen
sich selbst ist ein unschlagbarer Spieler geworden. Der wichtigste Parameter war die Exploration.

**[Klick]** Gemeinsam ist beiden Teilen eine Erfahrung: Ein einfacher Vergleich und eine ehrliche
Messung haben uns mehr geholfen als ein aufwendigeres Verfahren. In Teil I war der Maßstab das
triviale Modell „immer nein“, in Teil II die Wertetabelle.

## Folie 26: Vielen Dank

**Jonas** · 10 s

Vielen Dank für Ihre Aufmerksamkeit. Den Code, die Ergebnisdateien und beide Ausarbeitungen finden
Sie in unserem GitHub-Repository. Wir freuen uns auf Ihre Fragen.

---

## Anhang: Antworten auf mögliche Fragen

Nicht zum Vorlesen, nur zur Vorbereitung.

### Teil I (Jan)

- **Warum F1 für den Schwellenwert?** Die Aufgabe nennt keine Kosten für Fehlalarme und übersehenen
  Betrug. F1 ist dann ein neutrales Kriterium.
- **Warum nur 20 Prozent Precision?** Die Attribute enthalten wenig Signal. Drei verschiedene
  Verfahren kommen auf dieselbe Grenze.
- **Warum Random Forest und nicht logistische Regression?** Beide sind gleichwertig. Die Regel mit
  der AUC gibt formal den Ausschlag, der Unterschied ist aber kleiner als die Zufallsschwankung.
  Gewählt haben wir aus praktischen Gründen.
- **Warum kein Entscheidungsbaum?** Der Random Forest besteht aus 300 Entscheidungsbäumen. Ein
  einzelner Baum ist als Beispiel in der Ausarbeitung abgebildet.
- **Warum kein Undersampling wie in der Vorlesung?** Wir haben es für alle drei Verfahren getestet,
  mit 40, 20 und 10 Prozent und im Verhältnis 1 zu 1. Es bringt keinen Vorteil gegenüber dem
  Schwellenwert, bei 10 Prozent und 1 zu 1 sinkt die Trennschärfe. Einschränkung: Die Parameter
  der Verfahren haben wir für die kleineren Datenmengen nicht neu gewählt.
- **Warum hilft der Klassenausgleich nicht?** Er ändert die Rangfolge der Bestellungen kaum, nur
  die Höhe der Wahrscheinlichkeiten. Dasselbe erreicht der Schwellenwert.
- **Gibt es Overfitting?** Kein starkes. Die Testergebnisse liegen etwas unter denen der
  Kreuzvalidierung, beim Random Forest F1 0,272 gegenüber 0,275.

### Teil II (Jonas, Henning)

- **Ist das Bewerten aller Züge nicht doch ein Spielbaum?** Nein. Bewertet werden nur die
  Stellungen nach einem eigenen Zug. Eine Antwort des Gegners wird nicht durchgerechnet. So
  beschreibt es auch die Vorlesung für das TD-Netz.
- **Ist das Maximum im Lernziel nicht Minimax?** Nein. Es ist das Maximum aus der
  Q-Learning-Formel über die Züge, die mit genau einem Zug erreichbar sind. Es wird nichts
  durchsucht.
- **Benutzt der Spieler das Prüfprogramm?** Nein, es ist ein Messwerkzeug im Paket auswertung.
- **Warum Epsilon 0,5, so hoch?** Ein Gegner macht Züge, die das Programm selbst nie machen würde.
  Auch diese Stellungen müssen bewertet werden. Im Spiel selbst gibt es keinen Zufall. Optimal ist
  0,5 nicht unbedingt: In unserer Versuchsreihe war 0,3 nach 200.000 Partien etwas besser.
- **Warum gewinnt der untrainierte Spieler schon oft?** Vermutlich, weil er einen Zug, der sofort
  gewinnt, an den Regeln erkennt. Zwei rein zufällige Spieler: X gewinnt 58,5 Prozent.
- **Warum kein Framework wie Neuroph?** Das Netz ist klein, rund 130 Zeilen eigener Code. So steckt
  die gesamte Logik im eigenen Programm.
- **Wie lange dauert das Training?** 200.000 Partien rund 15 Sekunden, eine Million rund eine
  Minute.
