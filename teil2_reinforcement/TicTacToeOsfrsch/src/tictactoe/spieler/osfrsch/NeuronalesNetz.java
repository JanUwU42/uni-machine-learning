package tictactoe.spieler.osfrsch;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Random;

/**
 * Selbst geschriebenes neuronales Netz (mehrschichtiges Perzeptron) mit einer verdeckten Schicht
 * und einem Ausgabeneuron. Alle Neuronen verwenden den Tangens hyperbolicus, die Ausgabe liegt
 * also zwischen -1 und +1. Gelernt wird mit Backpropagation, ein Trainingsbeispiel je Schritt
 * (Online-Learning).
 */
public final class NeuronalesNetz implements Bewertungsfunktion {
	private final int eingaben;
	private final int verdeckt;
	private final double lernrate;
	/** Gewichte Eingabe -> verdeckte Schicht, je Neuron eine Zeile; letzte Spalte ist der Bias. */
	private final double[][] w1;
	/** Gewichte verdeckte Schicht -> Ausgabe; letztes Element ist der Bias. */
	private final double[] w2;
	private final double[] h;

	public NeuronalesNetz(int eingaben, int verdeckt, double lernrate, long startwert) {
		this.eingaben = eingaben;
		this.verdeckt = verdeckt;
		this.lernrate = lernrate;
		this.w1 = new double[verdeckt][eingaben + 1];
		this.w2 = new double[verdeckt + 1];
		this.h = new double[verdeckt];
		// kleine Zufallsgewichte: Zu Beginn bewertet das Netz jede Stellung mit ungefähr 0
		Random zufall = new Random(startwert);
		double g1 = Math.sqrt(1.0 / eingaben), g2 = Math.sqrt(1.0 / verdeckt);
		for (double[] zeile : w1)
			for (int i = 0; i < eingaben; i++)
				zeile[i] = (zufall.nextDouble() * 2 - 1) * g1;
		for (int j = 0; j < verdeckt; j++)
			w2[j] = (zufall.nextDouble() * 2 - 1) * g2;
	}

	/** Vorwärtsrechnung. Die Aktivierungen der verdeckten Schicht bleiben in h stehen. */
	private double berechne(double[] x) {
		double summe = w2[verdeckt];
		for (int j = 0; j < verdeckt; j++) {
			double[] w = w1[j];
			double a = w[eingaben];
			for (int i = 0; i < eingaben; i++)
				a += w[i] * x[i];
			h[j] = Math.tanh(a);
			summe += w2[j] * h[j];
		}
		return Math.tanh(summe);
	}

	@Override
	public double wert(Brett brett, int sicht) {
		return berechne(brett.kodiere(sicht));
	}

	/** Ein Schritt Gradientenabstieg für den quadratischen Fehler (ziel - ausgabe)^2 / 2. */
	@Override
	public void lerne(Brett brett, int sicht, double ziel) {
		double[] x = brett.kodiere(sicht);
		double y = berechne(x);
		double deltaAus = (ziel - y) * (1 - y * y);
		for (int j = 0; j < verdeckt; j++) {
			double deltaH = deltaAus * w2[j] * (1 - h[j] * h[j]);
			w2[j] += lernrate * deltaAus * h[j];
			double[] w = w1[j];
			for (int i = 0; i < eingaben; i++)
				w[i] += lernrate * deltaH * x[i];
			w[eingaben] += lernrate * deltaH;
		}
		w2[verdeckt] += lernrate * deltaAus;
	}

	public int getVerdeckt() {
		return verdeckt;
	}

	public int anzahlGewichte() {
		return verdeckt * (eingaben + 1) + verdeckt + 1;
	}

	@Override
	public void speichere(PrintWriter aus) {
		aus.println("NETZ " + eingaben + " " + verdeckt + " " + lernrate);
		for (double[] zeile : w1) {
			StringBuilder s = new StringBuilder();
			for (double g : zeile)
				s.append(g).append(' ');
			aus.println(s.toString().trim());
		}
		StringBuilder s = new StringBuilder();
		for (double g : w2)
			s.append(g).append(' ');
		aus.println(s.toString().trim());
	}

	/** Liest ein Netz; die Kopfzeile "NETZ eingaben verdeckt lernrate" wurde bereits gelesen. */
	public static NeuronalesNetz lies(String kopfzeile, BufferedReader ein) throws IOException {
		String[] k = kopfzeile.trim().split(" ");
		NeuronalesNetz netz = new NeuronalesNetz(Integer.parseInt(k[1]), Integer.parseInt(k[2]),
				Double.parseDouble(k[3]), 0);
		netz.lade(ein);
		return netz;
	}

	@Override
	public void lade(BufferedReader ein) throws IOException {
		for (double[] zeile : w1)
			liesZeile(ein, zeile);
		liesZeile(ein, w2);
	}

	private static void liesZeile(BufferedReader ein, double[] ziel) throws IOException {
		String zeile = ein.readLine();
		if (zeile == null)
			throw new IOException("Datei endet vorzeitig");
		String[] teile = zeile.trim().split(" ");
		if (teile.length != ziel.length)
			throw new IOException("Falsche Anzahl Gewichte: " + teile.length + " statt " + ziel.length);
		for (int i = 0; i < ziel.length; i++)
			ziel[i] = Double.parseDouble(teile[i]);
	}
}
