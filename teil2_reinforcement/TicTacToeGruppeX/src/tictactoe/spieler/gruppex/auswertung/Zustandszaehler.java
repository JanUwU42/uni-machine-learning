package tictactoe.spieler.gruppex.auswertung;

import java.util.HashSet;
import java.util.Set;

import tictactoe.spieler.gruppex.Brett;

/**
 * Zählt für die Problembeschreibung in der Ausarbeitung, wie viele Spielsituationen es gibt.
 * Reines Zählwerkzeug, NICHT Teil des Spielers.
 */
public final class Zustandszaehler {
	private final Set<String> stellungen = new HashSet<>();
	private final Set<String> endstellungen = new HashSet<>();
	private final Set<String> zuBewerten = new HashSet<>();
	private final Set<String> bisAufSymmetrie = new HashSet<>();
	private long partien, siegeX, siegeO, remis;
	/** Wahrscheinlichkeit der Ausgänge, wenn beide Seiten rein zufällig ziehen. */
	private double zufallX, zufallO, zufallRemis;

	/** Die acht Drehungen und Spiegelungen des Bretts als Feldvertauschungen. */
	private static final int[][] SYMMETRIEN = { { 0, 1, 2, 3, 4, 5, 6, 7, 8 }, { 6, 3, 0, 7, 4, 1, 8, 5, 2 },
			{ 8, 7, 6, 5, 4, 3, 2, 1, 0 }, { 2, 5, 8, 1, 4, 7, 0, 3, 6 }, { 2, 1, 0, 5, 4, 3, 8, 7, 6 },
			{ 6, 7, 8, 3, 4, 5, 0, 1, 2 }, { 0, 3, 6, 1, 4, 7, 2, 5, 8 }, { 8, 5, 2, 7, 4, 1, 6, 3, 0 } };

	private static String text(Brett b) {
		return b.schluessel(Brett.KREUZ);
	}

	private static String kanonisch(String s) {
		String kleinste = null;
		for (int[] p : SYMMETRIEN) {
			char[] c = new char[9];
			for (int i = 0; i < 9; i++)
				c[i] = s.charAt(p[i]);
			String t = new String(c);
			if (kleinste == null || t.compareTo(kleinste) < 0)
				kleinste = t;
		}
		return kleinste;
	}

	private void besuche(Brett brett, int amZug, double wahrscheinlichkeit) {
		String s = text(brett);
		stellungen.add(s);
		bisAufSymmetrie.add(kanonisch(s));
		int vorher = -amZug;
		if (brett.hatGewonnen(vorher) || brett.istVoll()) {
			endstellungen.add(s);
			partien++;
			if (brett.hatGewonnen(Brett.KREUZ)) {
				siegeX++;
				zufallX += wahrscheinlichkeit;
			} else if (brett.hatGewonnen(Brett.KREIS)) {
				siegeO++;
				zufallO += wahrscheinlichkeit;
			} else {
				remis++;
				zufallRemis += wahrscheinlichkeit;
			}
			return;
		}
		if (brett.anzahlBesetzt() > 0)
			zuBewerten.add(brett.schluessel(vorher)); // Stellung nach einem Zug, Partie läuft noch
		int frei = 9 - brett.anzahlBesetzt();
		for (int feld = 0; feld < 9; feld++) {
			if (!brett.istFrei(feld))
				continue;
			brett.setze(feld, amZug);
			besuche(brett, -amZug, wahrscheinlichkeit / frei);
			brett.raeume(feld);
		}
	}

	public static void main(String[] args) {
		Zustandszaehler z = new Zustandszaehler();
		z.besuche(new Brett(), Brett.KREUZ, 1.0);
		System.out.println("Obere Schranke 3^9 (jedes Feld leer, X oder O): " + (int) Math.pow(3, 9));
		System.out.println("Obere Schranke 9! (Reihenfolgen, alle Felder belegt): " + 362880);
		System.out.println("Im Spiel erreichbare Stellungen (inkl. leerem Brett): " + z.stellungen.size());
		System.out.println("  davon Endstellungen: " + z.endstellungen.size());
		System.out.println("  davon bis auf Drehung/Spiegelung verschieden: " + z.bisAufSymmetrie.size());
		System.out.println("Stellungen, die die Bewertungsfunktion bewerten muss: " + z.zuBewerten.size());
		System.out.println("Mögliche Partien (Zugfolgen): " + z.partien + " (Sieg X: " + z.siegeX + ", Sieg O: "
				+ z.siegeO + ", unentschieden: " + z.remis + ")");
		System.out.println(String.format(java.util.Locale.ROOT,
				"Wenn beide Seiten zufällig ziehen: Sieg X %.2f %%, Sieg O %.2f %%, unentschieden %.2f %%",
				100 * z.zufallX, 100 * z.zufallO, 100 * z.zufallRemis));
	}
}
