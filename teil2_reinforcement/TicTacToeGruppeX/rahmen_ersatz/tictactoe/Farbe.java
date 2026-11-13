package tictactoe;

/** Farbe: Kreuz, Kreis oder Leer. ERSATZKLASSE, nach dem Javadoc des Rahmenprogramms nachgebaut. */
public enum Farbe {
	Kreuz, Kreis, Leer;

	/** Gibt O, X oder _ aus */
	@Override
	public String toString() {
		return this == Kreuz ? "X" : this == Kreis ? "O" : "_";
	}

	/** 1 für Kreis, 2 für Kreuz, 0 wenn leer */
	public int toInt() {
		return this == Kreis ? 1 : this == Kreuz ? 2 : 0;
	}

	/** 1 für Kreis, -1 für Kreuz, 0 wenn leer */
	public int toInput() {
		return this == Kreis ? 1 : this == Kreuz ? -1 : 0;
	}

	/** Gegenteil einer Farbe: Kreuz ==> Kreis */
	public Farbe opposite() {
		return this == Kreuz ? Kreis : this == Kreis ? Kreuz : Leer;
	}
}
