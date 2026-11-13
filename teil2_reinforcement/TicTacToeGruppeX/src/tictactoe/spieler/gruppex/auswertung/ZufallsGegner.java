package tictactoe.spieler.gruppex.auswertung;

import java.util.Random;

import tictactoe.Farbe;
import tictactoe.Zug;
import tictactoe.spieler.ISpieler;

/**
 * Gegner, der zufällige erlaubte Züge macht. Entspricht dem Zufallsspieler aus dem Rahmenprogramm,
 * hat aber einen festen Zufallsstartwert, damit die Messungen wiederholbar sind.
 */
public final class ZufallsGegner implements ISpieler {
	private final Random zufall;
	private final boolean[] besetzt = new boolean[9];
	private String name;
	private Farbe farbe;

	public ZufallsGegner(String name, long startwert) {
		this.name = name;
		this.zufall = new Random(startwert);
	}

	@Override
	public void neuesSpiel(Farbe meineFarbe, int bedenkzeitInSekunden) {
		farbe = meineFarbe;
		java.util.Arrays.fill(besetzt, false);
	}

	@Override
	public Zug berechneZug(Zug vorherigerZug, long zeitKreuz, long zeitKreis) {
		if (vorherigerZug != null)
			besetzt[vorherigerZug.getZeile() * 3 + vorherigerZug.getSpalte()] = true;
		int feld;
		do {
			feld = zufall.nextInt(9);
		} while (besetzt[feld]);
		besetzt[feld] = true;
		return new Zug(feld / 3, feld % 3);
	}

	@Override
	public String getName() {
		return name;
	}

	@Override
	public void setName(String name) {
		this.name = name;
	}

	@Override
	public Farbe getFarbe() {
		return farbe;
	}

	@Override
	public void setFarbe(Farbe farbe) {
		this.farbe = farbe;
	}
}
