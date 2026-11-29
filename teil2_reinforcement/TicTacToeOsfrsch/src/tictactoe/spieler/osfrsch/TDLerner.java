package tictactoe.spieler.osfrsch;

import java.util.Random;

/**
 * Der Lernprozess: Temporal-Difference-Learning im Spiel gegen sich selbst.
 *
 * Bewertet werden Stellungen NACH einem eigenen Zug (aus der Sicht des Spielers, der gezogen
 * hat). Zu Beginn sind alle Bewertungen ungefähr 0. Das einzige Vorwissen sind die Regeln: Ein
 * Zug, der die Partie beendet, hat den Wert +1 (Sieg) oder 0 (unentschieden).
 */
public final class TDLerner {
	private final Bewertungsfunktion bewertung;
	private final Random zufall;
	/** Diskontierungsfaktor. Tic-Tac-Toe endet nach höchstens neun Zügen, deshalb 1. */
	private double diskont = 1.0;
	/** Anteil zufälliger Züge während des Lernens (Exploration); beim Spielen gibt es keine. */
	private double epsilon = 0.5;
	private long partien;

	/** Wert des besten Zugs, den {@link #besterZug} zuletzt gefunden hat. */
	private double besterWert;

	public TDLerner(Bewertungsfunktion bewertung, long startwert) {
		this.bewertung = bewertung;
		this.zufall = new Random(startwert);
	}

	/**
	 * Wert der Stellung, die entsteht, wenn der Spieler auf das Feld setzt, aus seiner Sicht. Endet
	 * die Partie mit diesem Zug, ist der Wert durch die Regeln bekannt, sonst schätzt ihn die
	 * Bewertungsfunktion.
	 */
	public double wertNachZug(Brett brett, int feld, int spieler) {
		brett.setze(feld, spieler);
		double wert;
		if (brett.hatGewonnen(spieler))
			wert = 1;
		else if (brett.istVoll())
			wert = 0;
		else
			wert = bewertung.wert(brett, spieler);
		brett.raeume(feld);
		return wert;
	}

	/**
	 * Bewertet alle freien Felder und liefert das Feld mit dem höchsten Wert. Es werden nur die
	 * unmittelbar erreichbaren Stellungen bewertet, es wird nicht vorausgerechnet.
	 *
	 * @param zufaelligBeiGleichstand bei gleich guten Zügen zufällig wählen (sonst das erste Feld)
	 */
	public int besterZug(Brett brett, int spieler, boolean zufaelligBeiGleichstand) {
		int bestes = -1, gleichGute = 0;
		double hoechster = Double.NEGATIVE_INFINITY;
		for (int feld = 0; feld < 9; feld++) {
			if (!brett.istFrei(feld))
				continue;
			double wert = wertNachZug(brett, feld, spieler);
			if (wert > hoechster) {
				hoechster = wert;
				bestes = feld;
				gleichGute = 1;
			} else if (wert == hoechster && zufaelligBeiGleichstand && zufall.nextInt(++gleichGute) == 0) {
				bestes = feld;
			}
		}
		besterWert = hoechster;
		return bestes;
	}

	private int zufaelligerZug(Brett brett) {
		int n = zufall.nextInt(9 - brett.anzahlBesetzt());
		for (int feld = 0; feld < 9; feld++)
			if (brett.istFrei(feld) && n-- == 0)
				return feld;
		throw new IllegalStateException("kein freies Feld");
	}

	/**
	 * Spielt eine Partie gegen sich selbst und lernt dabei nach jedem Zug.
	 *
	 * Sei s die Stellung, die der Spieler A mit seinem letzten Zug hinterlassen hat. Jetzt ist B am
	 * Zug und sucht seinen besten Zug mit dem Wert w (aus der Sicht von B). Was für B gut ist, ist
	 * für A schlecht, also ist s für A genau -w wert. Der TD-Lernschritt lautet deshalb:
	 *
	 * V(s) wird in Richtung -diskont * w verschoben.
	 *
	 * Als Zielwert dient immer der beste Zug von B, auch wenn B anschließend zum Ausprobieren
	 * einen zufälligen Zug spielt (Off-Policy, wie beim Q-Learning).
	 */
	public void spieleLernpartie() {
		Brett brett = new Brett();
		Brett vorherige = null; // Stellung nach dem letzten Zug des Gegners
		int spieler = Brett.KREUZ;
		while (true) {
			int feld = besterZug(brett, spieler, true);
			if (vorherige != null)
				bewertung.lerne(vorherige, -spieler, -diskont * besterWert);
			if (zufall.nextDouble() < epsilon)
				feld = zufaelligerZug(brett);
			brett.setze(feld, spieler);
			if (brett.hatGewonnen(spieler) || brett.istVoll())
				break; // Endstellungen müssen nicht gelernt werden, ihr Wert steht fest
			vorherige = brett.kopie();
			spieler = -spieler;
		}
		partien++;
	}

	public Bewertungsfunktion getBewertung() {
		return bewertung;
	}

	public long getPartien() {
		return partien;
	}

	public double getDiskont() {
		return diskont;
	}

	public void setDiskont(double diskont) {
		this.diskont = diskont;
	}

	public double getEpsilon() {
		return epsilon;
	}

	public void setEpsilon(double epsilon) {
		this.epsilon = epsilon;
	}
}
