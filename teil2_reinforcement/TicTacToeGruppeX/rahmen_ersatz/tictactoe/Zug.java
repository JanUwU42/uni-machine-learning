package tictactoe;

/** Ein Zug: Zeile und Spalte, jeweils 0..2. ERSATZKLASSE, nach dem Javadoc nachgebaut. */
public class Zug {
	private final int zeile;
	private final int spalte;

	public Zug(int zeile, int spalte) {
		this.zeile = zeile;
		this.spalte = spalte;
	}

	public int getZeile() {
		return zeile;
	}

	public int getSpalte() {
		return spalte;
	}
}
