package tictactoe.spieler.gruppex;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.PrintWriter;

/**
 * Zustandsbewertung (State-Value-Function): schätzt für eine Stellung, wie gut sie für den Spieler
 * ist, der gerade gezogen hat. +1 bedeutet sicherer Sieg, -1 sichere Niederlage, 0 unentschieden.
 */
public interface Bewertungsfunktion {

	/** Geschätzter Wert der Stellung aus der Sicht des Spielers, der zuletzt gezogen hat. */
	double wert(Brett brett, int sicht);

	/** Ein Lernschritt: Die Schätzung für diese Stellung wird in Richtung des Zielwerts verschoben. */
	void lerne(Brett brett, int sicht, double ziel);

	void speichere(PrintWriter aus) throws IOException;

	void lade(BufferedReader ein) throws IOException;
}
