package tictactoe;

/** Spielstand: OFFEN, GEWONNEN, UNENTSCHIEDEN, VERLOREN. ERSATZKLASSE, nach dem Javadoc nachgebaut. */
public enum Spielstand {
	OFFEN, GEWONNEN, UNENTSCHIEDEN, VERLOREN;

	/** (1) Gewonnen (-1) Verloren (0) Sonst */
	public int toInt() {
		return this == GEWONNEN ? 1 : this == VERLOREN ? -1 : 0;
	}
}
