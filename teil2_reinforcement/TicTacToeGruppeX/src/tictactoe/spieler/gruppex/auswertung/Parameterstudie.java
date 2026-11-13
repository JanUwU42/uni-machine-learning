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

import tictactoe.spieler.gruppex.NeuronalesNetz;
import tictactoe.spieler.gruppex.Spieler;

/**
 * Begründet die gewählten Parameter: Größe der verdeckten Schicht, Anteil zufälliger Züge
 * (Epsilon) und Lernrate werden einzeln variiert. Je Einstellung drei Startwerte und 200.000
 * Trainingspartien. Gütemaß ist die Zahl der Zugfolgen eines Gegners, gegen die der Spieler noch
 * verliert (0 = unschlagbar).
 *
 * Aufruf: Parameterstudie <Ausgabeordner>
 */
public class Parameterstudie {
	static final int PARTIEN = 200000;
	static final int STARTWERTE = 3;

	public static void main(String[] args) throws IOException {
		Path aus = Paths.get(args.length > 0 ? args[0] : "../ergebnisse");
		Files.createDirectories(aus);
		List<double[]> einstellungen = new ArrayList<>();
		for (int verdeckt : new int[] { 9, 18, 36, 72, 144 })
			for (double epsilon : new double[] { 0.1, 0.3, 0.5, 0.7, 1.0 })
				einstellungen.add(new double[] { verdeckt, epsilon, Spieler.LERNRATE });
		for (double lernrate : new double[] { 0.002, 0.005, 0.02, 0.05 })
			einstellungen.add(new double[] { Spieler.VERDECKTE_NEURONEN, 0.5, lernrate });

		List<String> zeilen = einstellungen.parallelStream().map(e -> {
			double summe = 0, max = 0;
			for (long startwert = 1; startwert <= STARTWERTE; startwert++) {
				Spieler s = new Spieler("L", new NeuronalesNetz(27, (int) e[0], e[2], startwert), startwert);
				s.getLerner().setEpsilon(e[1]);
				Hilfe.trainiere(s, PARTIEN);
				long v = Hilfe.verlustfolgen(s);
				summe += v;
				max = Math.max(max, v);
			}
			return String.format(Locale.ROOT, "%.0f;%.1f;%.3f;%.1f;%.0f", e[0], e[1], e[2], summe / STARTWERTE, max);
		}).collect(Collectors.toList());

		try (PrintWriter p = new PrintWriter(Files.newBufferedWriter(aus.resolve("parameterstudie.csv")))) {
			p.println("verdeckte_neuronen;epsilon;lernrate;verlustfolgen_mittel;verlustfolgen_max");
			zeilen.forEach(p::println);
		}
		System.out.println("Verlustfolgen nach " + PARTIEN + " Trainingspartien (Mittel über " + STARTWERTE
				+ " Startwerte, in Klammern das Maximum)");
		System.out.println("verdeckte Neuronen; Epsilon; Lernrate; Mittel; Maximum");
		zeilen.forEach(System.out::println);
	}
}
