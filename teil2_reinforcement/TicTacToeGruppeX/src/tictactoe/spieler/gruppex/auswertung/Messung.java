package tictactoe.spieler.gruppex.auswertung;

import tictactoe.TicTacToe;
import tictactoe.spieler.ISpieler;

/** Lässt zwei Spieler über das Rahmenprogramm gegeneinander antreten und zählt die Ergebnisse. */
public final class Messung {
	/** Ergebnisse aus der Sicht des ersten Spielers. */
	public static final class Bilanz {
		public int siege, remis, niederlagen;

		public int partien() {
			return siege + remis + niederlagen;
		}

		public double anteilSiege() {
			return (double) siege / partien();
		}

		public double anteilNiederlagen() {
			return (double) niederlagen / partien();
		}

		@Override
		public String toString() {
			return siege + " Siege, " + remis + " Remis, " + niederlagen + " Niederlagen";
		}
	}

	private Messung() {
	}

	/**
	 * @param alsKreuz true: der Spieler spielt X und beginnt; false: er spielt O und zieht als Zweiter
	 */
	public static Bilanz spiele(ISpieler spieler, ISpieler gegner, int partien, boolean alsKreuz) {
		TicTacToe spiel = new TicTacToe();
		Bilanz b = new Bilanz();
		for (int i = 0; i < partien; i++) {
			ISpieler gewinner = alsKreuz ? spiel.neuesSpiel(spieler, gegner, 150, false)
					: spiel.neuesSpiel(gegner, spieler, 150, false);
			if (gewinner == spieler)
				b.siege++;
			else if (gewinner == null)
				b.remis++;
			else
				b.niederlagen++;
		}
		return b;
	}
}
