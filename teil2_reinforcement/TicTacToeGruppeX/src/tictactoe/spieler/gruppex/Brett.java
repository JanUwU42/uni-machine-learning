package tictactoe.spieler.gruppex;

/**
 * Internes Spielbrett des lernenden Spielers. Die neun Felder sind zeilenweise von 0 bis 8
 * nummeriert (Feld = Zeile * 3 + Spalte). Die Klasse kennt nur die Spielregeln: welche Felder
 * frei sind und wann eine Partie beendet ist.
 */
public final class Brett {
	public static final int KREUZ = 1;
	public static final int KREIS = -1;
	public static final int LEER = 0;

	/** Die acht Dreierreihen (Regelwissen: wann ist das Spiel gewonnen). */
	private static final int[][] REIHEN = { { 0, 1, 2 }, { 3, 4, 5 }, { 6, 7, 8 }, { 0, 3, 6 }, { 1, 4, 7 },
			{ 2, 5, 8 }, { 0, 4, 8 }, { 2, 4, 6 } };

	private final int[] felder = new int[9];
	private int besetzt;

	public Brett kopie() {
		Brett b = new Brett();
		System.arraycopy(felder, 0, b.felder, 0, 9);
		b.besetzt = besetzt;
		return b;
	}

	public int feld(int nr) {
		return felder[nr];
	}

	public boolean istFrei(int nr) {
		return felder[nr] == LEER;
	}

	public void setze(int nr, int spieler) {
		felder[nr] = spieler;
		besetzt++;
	}

	/** Nimmt einen Stein wieder vom Brett (wird beim Bewerten der möglichen Züge gebraucht). */
	public void raeume(int nr) {
		felder[nr] = LEER;
		besetzt--;
	}

	public int anzahlBesetzt() {
		return besetzt;
	}

	public boolean istVoll() {
		return besetzt == 9;
	}

	public boolean hatGewonnen(int spieler) {
		for (int[] r : REIHEN)
			if (felder[r[0]] == spieler && felder[r[1]] == spieler && felder[r[2]] == spieler)
				return true;
		return false;
	}

	public boolean istBeendet() {
		return istVoll() || hatGewonnen(KREUZ) || hatGewonnen(KREIS);
	}

	/**
	 * Eingabevektor für das neuronale Netz aus der Sicht eines Spielers: je Feld drei Neuronen
	 * (eigener Stein, gegnerischer Stein, leer), von denen genau eines den Wert 1 hat. Weil nur
	 * zwischen "eigen" und "gegnerisch" unterschieden wird, gilt dieselbe Bewertung für X und O.
	 */
	public double[] kodiere(int sicht) {
		double[] x = new double[27];
		for (int i = 0; i < 9; i++) {
			if (felder[i] == sicht)
				x[i] = 1;
			else if (felder[i] == -sicht)
				x[9 + i] = 1;
			else
				x[18 + i] = 1;
		}
		return x;
	}

	/** Schlüssel für die Wertetabelle: neun Zeichen aus der Sicht eines Spielers. */
	public String schluessel(int sicht) {
		char[] c = new char[9];
		for (int i = 0; i < 9; i++)
			c[i] = felder[i] == sicht ? 'E' : felder[i] == -sicht ? 'G' : '_';
		return new String(c);
	}

	@Override
	public String toString() {
		StringBuilder s = new StringBuilder();
		for (int i = 0; i < 9; i++) {
			s.append(felder[i] == KREUZ ? 'X' : felder[i] == KREIS ? 'O' : '_');
			s.append(i % 3 == 2 ? '\n' : ' ');
		}
		return s.toString();
	}
}
