package tictactoe;

/** Bildet ein TicTacToe-Spielfeld als 3x3 Matrix ab. ERSATZKLASSE, nach dem Javadoc nachgebaut. */
public class Spielfeld implements Cloneable {
	private static final int[][] REIHEN = { { 0, 1, 2 }, { 3, 4, 5 }, { 6, 7, 8 }, { 0, 3, 6 }, { 1, 4, 7 },
			{ 2, 5, 8 }, { 0, 4, 8 }, { 2, 4, 6 } };
	private Farbe[] felder = new Farbe[9];

	public Spielfeld() {
		java.util.Arrays.fill(felder, Farbe.Leer);
	}

	@Override
	public Spielfeld clone() {
		Spielfeld kopie = new Spielfeld();
		kopie.felder = felder.clone();
		return kopie;
	}

	public void setFarbe(int zeile, int spalte, Farbe farbe) {
		felder[zeile * 3 + spalte] = farbe;
	}

	public Farbe getFarbe(int zeile, int spalte) {
		return felder[zeile * 3 + spalte];
	}

	/** Prüft für ein gegebenes Spielbrett, ob die Farbe dort gewonnen hat */
	public Spielstand pruefeGewinn(Farbe spieler) {
		boolean voll = true;
		for (Farbe f : felder)
			voll &= f != Farbe.Leer;
		for (int[] r : REIHEN) {
			Farbe f = felder[r[0]];
			if (f != Farbe.Leer && f == felder[r[1]] && f == felder[r[2]])
				return f == spieler ? Spielstand.GEWONNEN : Spielstand.VERLOREN;
		}
		return voll ? Spielstand.UNENTSCHIEDEN : Spielstand.OFFEN;
	}
}
