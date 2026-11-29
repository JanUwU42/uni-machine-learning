package tictactoe.spieler.osfrsch.auswertung;

import tictactoe.spieler.osfrsch.Spieler;

/** Kleine Hilfsfunktionen für die Auswertungsprogramme. */
final class Hilfe {
	private Hilfe() {
	}

	/** Trainiert den Spieler mit genau der angegebenen Zahl von Partien gegen sich selbst. */
	static void trainiere(Spieler spieler, long partien) {
		long[] rest = { partien };
		spieler.trainieren(() -> rest[0]-- <= 0);
	}

	/** Zahl der Zugfolgen eines Gegners, gegen die der Spieler verliert (als X und als O zusammen). */
	static long verlustfolgen(Spieler spieler) {
		return Vollpruefung.pruefe(spieler.getLerner(), true).niederlagen
				+ Vollpruefung.pruefe(spieler.getLerner(), false).niederlagen;
	}
}
