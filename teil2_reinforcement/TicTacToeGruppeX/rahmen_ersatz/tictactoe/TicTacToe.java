package tictactoe;

import tictactoe.spieler.ISpieler;

/**
 * Führt ein Spiel zwischen zwei Spielern durch. ERSATZKLASSE: Die ausgegebene TicTacToe.jar enthält
 * diese Klasse nicht, sie wurde nach dem Javadoc und Abschnitt 5 der Aufgabenstellung nachgebaut.
 */
public class TicTacToe {
	private Spielfeld feld = new Spielfeld();

	/**
	 * Erzeugt ein neues Spiel, das bis zum Ende durchgespielt wird.
	 *
	 * @param spielerKreuz spielt Kreuz und beginnt
	 * @param spielerKreis spielt Kreis
	 * @return Gewinner, null bei Unentschieden
	 */
	public ISpieler neuesSpiel(ISpieler spielerKreuz, ISpieler spielerKreis, int bedenkzeitInSek, boolean debug) {
		feld = new Spielfeld();
		spielerKreuz.neuesSpiel(Farbe.Kreuz, bedenkzeitInSek);
		spielerKreis.neuesSpiel(Farbe.Kreis, bedenkzeitInSek);
		ISpieler amZug = spielerKreuz;
		Farbe farbe = Farbe.Kreuz;
		Zug vorherigerZug = null;
		while (true) {
			ISpieler anderer = amZug == spielerKreuz ? spielerKreis : spielerKreuz;
			Zug zug;
			try {
				zug = amZug.berechneZug(vorherigerZug, 0, 0);
			} catch (IllegalerZugException e) {
				return amZug; // der Gegner hat nach Meinung des Spielers illegal gezogen
			}
			if (zug == null || zug.getZeile() < 0 || zug.getZeile() > 2 || zug.getSpalte() < 0 || zug.getSpalte() > 2
					|| feld.getFarbe(zug.getZeile(), zug.getSpalte()) != Farbe.Leer)
				return anderer; // illegaler Zug verliert
			feld.setFarbe(zug.getZeile(), zug.getSpalte(), farbe);
			if (debug) {
				System.out.println(amZug.getName() + " (" + farbe + ") setzt auf Zeile " + zug.getZeile() + ", Spalte "
						+ zug.getSpalte());
				druckeBrett();
			}
			Spielstand stand = feld.pruefeGewinn(farbe);
			if (stand == Spielstand.GEWONNEN)
				return amZug;
			if (stand == Spielstand.UNENTSCHIEDEN)
				return null;
			vorherigerZug = zug;
			amZug = anderer;
			farbe = farbe.opposite();
		}
	}

	/** Gibt das Brett auf dem Bildschirm aus. */
	public void druckeBrett() {
		for (int z = 0; z < 3; z++)
			System.out.println(feld.getFarbe(z, 0) + " " + feld.getFarbe(z, 1) + " " + feld.getFarbe(z, 2));
		System.out.println();
	}
}
