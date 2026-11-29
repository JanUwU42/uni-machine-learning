package tictactoe.spieler.osfrsch;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.HashMap;
import java.util.Map;

/**
 * Vergleichsvariante ohne neuronales Netz: Für jede Stellung wird der Wert einzeln in einer
 * Tabelle gespeichert (klassisches TD-Learning). Unbekannte Stellungen haben den Wert 0.
 */
public final class Wertetabelle implements Bewertungsfunktion {
	private final Map<String, Double> werte = new HashMap<>();
	private final double lernrate;

	public Wertetabelle(double lernrate) {
		this.lernrate = lernrate;
	}

	@Override
	public double wert(Brett brett, int sicht) {
		Double w = werte.get(brett.schluessel(sicht));
		return w == null ? 0 : w;
	}

	/** V(s) = V(s) + Lernrate * (Ziel - V(s)) */
	@Override
	public void lerne(Brett brett, int sicht, double ziel) {
		String s = brett.schluessel(sicht);
		double alt = werte.getOrDefault(s, 0.0);
		werte.put(s, alt + lernrate * (ziel - alt));
	}

	public int anzahlEintraege() {
		return werte.size();
	}

	@Override
	public void speichere(PrintWriter aus) {
		aus.println("TABELLE " + lernrate);
		for (Map.Entry<String, Double> e : werte.entrySet())
			aus.println(e.getKey() + " " + e.getValue());
	}

	@Override
	public void lade(BufferedReader ein) throws IOException {
		werte.clear();
		for (String zeile = ein.readLine(); zeile != null; zeile = ein.readLine()) {
			String[] teile = zeile.trim().split(" ");
			if (teile.length == 2)
				werte.put(teile[0], Double.parseDouble(teile[1]));
		}
	}
}
