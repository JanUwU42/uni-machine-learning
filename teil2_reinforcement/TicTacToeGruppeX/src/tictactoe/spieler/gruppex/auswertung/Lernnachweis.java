package tictactoe.spieler.gruppex.auswertung;

import java.io.IOException;
import java.io.PrintWriter;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;
import java.util.stream.Collectors;
import java.util.stream.IntStream;

import tictactoe.spieler.gruppex.Bewertungsfunktion;
import tictactoe.spieler.gruppex.NeuronalesNetz;
import tictactoe.spieler.gruppex.Spieler;
import tictactoe.spieler.gruppex.Wertetabelle;

/**
 * Nachweis, dass der Spieler lernt: Nach 0, 1.000, ... 1.000.000 Trainingspartien wird gemessen,
 * wie der Spieler gegen einen Zufallsgegner abschneidet (je 5.000 Partien als X und als O) und
 * gegen wie viele Zugfolgen eines beliebigen Gegners er noch verliert. Das Ganze für fünf
 * Zufallsstartwerte und für beide Varianten (neuronales Netz, Wertetabelle).
 *
 * Aufruf: Lernnachweis <Ausgabeordner>
 */
public class Lernnachweis {
	static final long[] MESSPUNKTE = { 0, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000 };
	static final int STARTWERTE = 5;
	static final int PARTIEN = 5000;

	public static void main(String[] args) throws IOException {
		Path aus = Paths.get(args.length > 0 ? args[0] : "../ergebnisse");
		Files.createDirectories(aus);
		List<String> zeilen = new ArrayList<>();
		for (String variante : new String[] { "Netz", "Tabelle" }) {
			List<List<double[]>> laeufe = IntStream.rangeClosed(1, STARTWERTE).parallel()
					.mapToObj(s -> lauf(variante, s)).collect(Collectors.toList());
			for (int s = 0; s < STARTWERTE; s++)
				for (int m = 0; m < MESSPUNKTE.length; m++) {
					double[] w = laeufe.get(s).get(m);
					zeilen.add(String.format(Locale.ROOT, "%s;%d;%d;%.0f;%.0f;%.0f;%.0f;%.0f;%.0f;%.0f;%.0f", variante,
							s + 1, MESSPUNKTE[m], w[0], w[1], w[2], w[3], w[4], w[5], w[6], w[7]));
				}
			// Mittelwerte über die Startwerte, als Anteile in Prozent (für das Diagramm)
			try (PrintWriter p = new PrintWriter(Files.newBufferedWriter(aus.resolve("lernkurve_" + variante.toLowerCase() + ".csv")))) {
				p.println("partien;x_sieg;x_remis;x_niederlage;o_sieg;o_remis;o_niederlage;verlustfolgen_mittel;verlustfolgen_max;laeufe_unschlagbar");
				System.out.println("\n" + variante + ": Mittel über " + STARTWERTE + " Startwerte, je " + PARTIEN
						+ " Partien gegen den Zufallsgegner");
				System.out.println(" Partien |  als X: Sieg  Remis  Niederl. |  als O: Sieg  Remis  Niederl. | Verlustfolgen (Mittel/Max) | unschlagbar");
				for (int m = 0; m < MESSPUNKTE.length; m++) {
					double[] mittel = new double[8];
					double max = 0;
					int unschlagbar = 0;
					for (List<double[]> l : laeufe) {
						double[] w = l.get(m);
						for (int i = 0; i < 8; i++)
							mittel[i] += w[i] / STARTWERTE;
						max = Math.max(max, w[6] + w[7]);
						if (w[6] + w[7] == 0)
							unschlagbar++;
					}
					double f = 100.0 / PARTIEN;
					p.println(String.format(Locale.ROOT, "%d;%.2f;%.2f;%.2f;%.2f;%.2f;%.2f;%.1f;%.0f;%d", MESSPUNKTE[m],
							mittel[0] * f, mittel[1] * f, mittel[2] * f, mittel[3] * f, mittel[4] * f, mittel[5] * f,
							mittel[6] + mittel[7], max, unschlagbar));
					System.out.println(String.format(Locale.ROOT,
							"%8d |       %5.1f%%  %5.1f%%  %5.2f%%  |       %5.1f%%  %5.1f%%  %5.2f%%  |       %6.1f / %3.0f         |   %d von %d",
							MESSPUNKTE[m], mittel[0] * f, mittel[1] * f, mittel[2] * f, mittel[3] * f, mittel[4] * f,
							mittel[5] * f, mittel[6] + mittel[7], max, unschlagbar, STARTWERTE));
				}
			}
		}
		try (PrintWriter p = new PrintWriter(Files.newBufferedWriter(aus.resolve("lernkurve_einzelwerte.csv")))) {
			p.println("variante;startwert;partien;x_siege;x_remis;x_niederlagen;o_siege;o_remis;o_niederlagen;verlustfolgen_x;verlustfolgen_o");
			zeilen.forEach(p::println);
		}
	}

	/** Ein Trainingslauf; liefert je Messpunkt: X Sieg/Remis/Niederlage, O ebenso, Verlustfolgen X, O. */
	static List<double[]> lauf(String variante, long startwert) {
		Bewertungsfunktion b = variante.equals("Netz")
				? new NeuronalesNetz(27, Spieler.VERDECKTE_NEURONEN, Spieler.LERNRATE, startwert)
				: new Wertetabelle(0.2);
		Spieler spieler = new Spieler(variante, b, startwert);
		List<double[]> ergebnis = new ArrayList<>();
		long trainiert = 0;
		for (long messpunkt : MESSPUNKTE) {
			Hilfe.trainiere(spieler, messpunkt - trainiert);
			trainiert = messpunkt;
			// der Zufallsgegner bekommt bei jedem Messpunkt dieselben Startwerte
			Messung.Bilanz x = Messung.spiele(spieler, new ZufallsGegner("Zufall", 1000 + startwert), PARTIEN, true);
			Messung.Bilanz o = Messung.spiele(spieler, new ZufallsGegner("Zufall", 2000 + startwert), PARTIEN, false);
			ergebnis.add(new double[] { x.siege, x.remis, x.niederlagen, o.siege, o.remis, o.niederlagen,
					Vollpruefung.pruefe(spieler.getLerner(), true).niederlagen,
					Vollpruefung.pruefe(spieler.getLerner(), false).niederlagen });
		}
		return ergebnis;
	}
}
