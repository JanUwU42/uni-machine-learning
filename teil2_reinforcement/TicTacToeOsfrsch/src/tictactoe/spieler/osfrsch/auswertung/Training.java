package tictactoe.spieler.osfrsch.auswertung;

import java.io.IOException;
import java.util.Locale;

import tictactoe.spieler.osfrsch.Brett;
import tictactoe.spieler.osfrsch.NeuronalesNetz;
import tictactoe.spieler.osfrsch.Spieler;
import tictactoe.spieler.osfrsch.TDLerner;

/**
 * Trainiert das Netz, das mit dem Spieler ausgeliefert wird, und speichert es.
 *
 * Aufruf: Training <Zieldatei> [Anzahl Partien]
 */
public class Training {
	public static void main(String[] args) throws IOException {
		String ziel = args.length > 0 ? args[0] : "src/tictactoe/spieler/osfrsch/" + Spieler.WISSEN;
		long partien = args.length > 1 ? Long.parseLong(args[1]) : 1000000;

		Spieler spieler = Spieler.untrainiert("Lernender Spieler", Spieler.STARTWERT);
		TDLerner lerner = spieler.getLerner();
		NeuronalesNetz netz = (NeuronalesNetz) lerner.getBewertung();
		System.out.println("Netz: 27 Eingaben, " + netz.getVerdeckt() + " verdeckte Neuronen, 1 Ausgabe, "
				+ netz.anzahlGewichte() + " Gewichte");
		System.out.println("Lernrate " + Spieler.LERNRATE + ", Epsilon " + lerner.getEpsilon() + ", Diskont "
				+ lerner.getDiskont() + ", Startwert " + Spieler.STARTWERT);
		zeigeEroeffnung("Bewertung der neun Eröffnungszüge vor dem Training", lerner);

		long start = System.currentTimeMillis();
		Hilfe.trainiere(spieler, partien);
		System.out.println(partien + " Partien gegen sich selbst in " + (System.currentTimeMillis() - start) / 1000
				+ " Sekunden");
		zeigeEroeffnung("Bewertung der neun Eröffnungszüge nach dem Training", lerner);

		// Beispiel: X droht in der oberen Reihe, O ist am Zug. Bewertung der Züge aus Sicht von O.
		Brett b = new Brett();
		b.setze(0, Brett.KREUZ);
		b.setze(4, Brett.KREIS);
		b.setze(1, Brett.KREUZ);
		System.out.println("Beispielstellung (O am Zug):\n" + b + "Bewertung der Züge von O:");
		zeige(lerner, b, Brett.KREIS);

		for (boolean alsKreuz : new boolean[] { true, false }) {
			Vollpruefung p = Vollpruefung.pruefe(lerner, alsKreuz);
			System.out.println("Alle Zugfolgen eines Gegners, Spieler als " + (alsKreuz ? "X" : "O") + ": " + p.partien()
					+ " Partien, " + p.siege + " Siege, " + p.remis + " Remis, " + p.niederlagen + " Niederlagen"
					+ (p.beispielNiederlage == null ? "" : " (z. B. Felder " + p.beispielNiederlage + ")"));
		}
		spieler.speichereWissen(ziel);
		System.out.println("Gespeichert: " + ziel);
	}

	private static void zeigeEroeffnung(String titel, TDLerner lerner) {
		System.out.println(titel + ":");
		zeige(lerner, new Brett(), Brett.KREUZ);
	}

	/** Gibt für jedes freie Feld den Wert aus, den ein Zug dorthin für den Spieler hätte. */
	private static void zeige(TDLerner lerner, Brett brett, int spieler) {
		for (int z = 0; z < 3; z++) {
			StringBuilder s = new StringBuilder("  ");
			for (int sp = 0; sp < 3; sp++) {
				int feld = z * 3 + sp;
				s.append(brett.istFrei(feld) ? String.format(Locale.ROOT, "%+.2f  ", lerner.wertNachZug(brett, feld, spieler))
						: (brett.feld(feld) == Brett.KREUZ ? "  X    " : "  O    "));
			}
			System.out.println(s);
		}
	}
}
