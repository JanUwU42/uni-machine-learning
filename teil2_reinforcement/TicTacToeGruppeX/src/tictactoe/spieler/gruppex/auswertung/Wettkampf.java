package tictactoe.spieler.gruppex.auswertung;

import tictactoe.TicTacToe;
import tictactoe.spieler.AbbruchNachIterationen;
import tictactoe.spieler.ILernenderSpieler;
import tictactoe.spieler.ISpieler;
import tictactoe.spieler.beispiel.Zufallsspieler;
import tictactoe.spieler.gruppex.Spieler;

/**
 * Die Klasse Wettkampf aus dem Rahmenprogramm mit unserem Spieler: 2000 Partien gegen den
 * Zufallsspieler vor dem Training, dann 200.000 Trainingspartien, dann wieder 2000 Partien.
 * Geändert wurde gegenüber der Vorlage nur: unser Spieler statt des Musters, Zählung der
 * Unentschieden und die Ausgabe bei einem unentschiedenen Einzelspiel.
 */
public class Wettkampf {

	public static void main(String[] args) {
		ISpieler spieler1 = new Zufallsspieler("Zufall");
		// untrainierter Spieler; "new Spieler(name)" würde das mitgelieferte, fertige Netz laden
		ILernenderSpieler spieler2 = Spieler.untrainiert("Lernender Spieler", Spieler.STARTWERT);

		TicTacToe spiel = new TicTacToe();

		System.out.println("Vor dem Training");
		wettkampf(spiel, spieler1, spieler2);

		System.out.println("Starte Training mit 200000 Iterationen. Bitte haben Sie etwas Geduld!");
		long starttime = System.currentTimeMillis();
		spieler2.trainieren(new AbbruchNachIterationen(200000));
		long endtime = System.currentTimeMillis();
		System.out.println("Training beendet. Gesamtdauer in Sekunden: " + ((endtime - starttime) / 1000));
		wettkampf(spiel, spieler1, spieler2);

		System.out.println("Ein Einzelspiel im DEBUG-Modus, lernender Spieler startet mit X");
		System.out.println("===============================================================");
		System.out.println("Gewonnen hat: " + name(spiel.neuesSpiel(spieler2, spieler1, 150, true)));
		System.out.println();
		System.out.println("Ein Einzelspiel im DEBUG-Modus, lernender Spieler zweiter mit O");
		System.out.println("===============================================================");
		System.out.println("Gewonnen hat: " + name(spiel.neuesSpiel(spieler1, spieler2, 150, true)));
	}

	private static void wettkampf(TicTacToe spiel, ISpieler spieler1, ISpieler spieler2) {
		int gewinne1 = 0, gewinne2 = 0, unentschieden = 0;
		System.out.println(spieler1.getName() + " gegen " + spieler2.getName());
		System.out.println("=======================================================");
		for (long i = 0; i < 1000; i++) {
			for (int runde = 0; runde < 2; runde++) {
				ISpieler gewinner = runde == 0 ? spiel.neuesSpiel(spieler1, spieler2, 150, false)
						: spiel.neuesSpiel(spieler2, spieler1, 150, false);
				if (gewinner == spieler1)
					gewinne1++;
				else if (gewinner == spieler2)
					gewinne2++;
				else
					unentschieden++;
			}
		}
		System.out.println("Gewinne " + spieler1.getName() + ": " + gewinne1 + ". Gewinne " + spieler2.getName()
				+ ": " + gewinne2 + ". Unentschieden: " + unentschieden);
		System.out.println();
	}

	private static String name(ISpieler gewinner) {
		return gewinner == null ? "niemand (unentschieden)" : gewinner.getName();
	}
}
