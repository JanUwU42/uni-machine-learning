package tictactoe.spieler.gruppex.auswertung;

import tictactoe.spieler.gruppex.Brett;
import tictactoe.spieler.gruppex.TDLerner;

/**
 * Prüfwerkzeug, NICHT Teil des Spielers: Spielt die fertige Strategie gegen jede denkbare Zugfolge
 * eines Gegners und zählt, wie die Partien ausgehen. Damit lässt sich feststellen, ob der Spieler
 * überhaupt noch verlieren kann. Der Spieler selbst benutzt diese Klasse weder beim Lernen noch
 * beim Spielen; seine Züge kommen ausschließlich aus {@link TDLerner#besterZug}.
 */
public final class Vollpruefung {
	public long siege, remis, niederlagen;
	/** Eine Partie, die der Spieler verliert (Felder in Zugreihenfolge), falls es eine gibt. */
	public String beispielNiederlage;

	private final TDLerner lerner;
	private final int spieler;

	private Vollpruefung(TDLerner lerner, int spieler) {
		this.lerner = lerner;
		this.spieler = spieler;
	}

	/** @param alsKreuz true: der Spieler beginnt mit X; false: der Gegner beginnt */
	public static Vollpruefung pruefe(TDLerner lerner, boolean alsKreuz) {
		Vollpruefung p = new Vollpruefung(lerner, alsKreuz ? Brett.KREUZ : Brett.KREIS);
		p.verfolge(new Brett(), Brett.KREUZ, "");
		return p;
	}

	public long partien() {
		return siege + remis + niederlagen;
	}

	private void verfolge(Brett brett, int amZug, String verlauf) {
		if (amZug == spieler) {
			int feld = lerner.besterZug(brett, spieler, false);
			brett.setze(feld, spieler);
			if (brett.hatGewonnen(spieler))
				siege++;
			else if (brett.istVoll())
				remis++;
			else
				verfolge(brett, -amZug, verlauf + feld);
			brett.raeume(feld);
		} else {
			for (int feld = 0; feld < 9; feld++) {
				if (!brett.istFrei(feld))
					continue;
				brett.setze(feld, amZug);
				if (brett.hatGewonnen(amZug)) {
					niederlagen++;
					if (beispielNiederlage == null)
						beispielNiederlage = verlauf + feld;
				} else if (brett.istVoll())
					remis++;
				else
					verfolge(brett, -amZug, verlauf + feld);
				brett.raeume(feld);
			}
		}
	}
}
