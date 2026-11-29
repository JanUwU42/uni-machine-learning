package tictactoe.spieler.osfrsch;

import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.PrintWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Paths;

import tictactoe.Farbe;
import tictactoe.IllegalerZugException;
import tictactoe.Zug;
import tictactoe.spieler.IAbbruchbedingung;
import tictactoe.spieler.ILernenderSpieler;

/**
 * Selbstlernender Tic-Tac-Toe-Spieler. Ein neuronales Netz bewertet Stellungen, gelernt wird mit
 * TD-Learning im Spiel gegen sich selbst (siehe {@link TDLerner}). Es werden weder Spielbäume
 * noch Strategieregeln verwendet.
 */
public class Spieler implements ILernenderSpieler {
	/** Mitgeliefertes, bereits trainiertes Netz (liegt neben dieser Klasse). */
	public static final String WISSEN = "wissen.txt";
	public static final int VERDECKTE_NEURONEN = 72;
	public static final double LERNRATE = 0.01;
	public static final long STARTWERT = 1;

	// Auf dem internen Brett sind die eigenen Steine immer +1 und die des Gegners -1.
	private static final int ICH = 1;
	private static final int GEGNER = -1;

	private String name;
	private Farbe farbe;
	private Brett brett = new Brett();
	private TDLerner lerner;

	/**
	 * Erzeugt einen fertig trainierten Spieler: Das mitgelieferte Netz wird geladen. Fehlt die
	 * Datei, ist der Spieler untrainiert und muss mit {@link #trainieren} trainiert werden.
	 */
	public Spieler(String name) {
		this(name, new NeuronalesNetz(27, VERDECKTE_NEURONEN, LERNRATE, STARTWERT), STARTWERT);
		try (InputStream ein = Spieler.class.getResourceAsStream(WISSEN)) {
			if (ein != null)
				lies(new BufferedReader(new InputStreamReader(ein, StandardCharsets.UTF_8)));
			else
				System.err.println("Mitgeliefertes Wissen (" + WISSEN + ") nicht gefunden, Spieler ist untrainiert. "
						+ "Die Datei muss neben Spieler.class liegen.");
		} catch (IOException | RuntimeException e) {
			System.err.println("Mitgeliefertes Wissen nicht lesbar, Spieler ist untrainiert: " + e.getMessage());
		}
	}

	/** Erzeugt einen Spieler mit einer frischen (untrainierten) Bewertungsfunktion. */
	public Spieler(String name, Bewertungsfunktion bewertung, long startwert) {
		this.name = name;
		this.lerner = new TDLerner(bewertung, startwert);
	}

	/** Untrainierter Spieler mit neuronalem Netz in der Standardgröße. */
	public static Spieler untrainiert(String name, long startwert) {
		return new Spieler(name, new NeuronalesNetz(27, VERDECKTE_NEURONEN, LERNRATE, startwert), startwert);
	}

	@Override
	public void neuesSpiel(Farbe meineFarbe, int bedenkzeitInSekunden) {
		this.farbe = meineFarbe;
		this.brett = new Brett();
	}

	@Override
	public Zug berechneZug(Zug vorherigerZug, long zeitKreuz, long zeitKreis) throws IllegalerZugException {
		// Absicherung, falls neuesSpiel(..) nicht aufgerufen wurde
		if (vorherigerZug == null || brett.istBeendet())
			brett = new Brett();
		if (vorherigerZug != null) {
			int z = vorherigerZug.getZeile(), s = vorherigerZug.getSpalte();
			if (z < 0 || z > 2 || s < 0 || s > 2 || !brett.istFrei(z * 3 + s))
				throw new IllegalerZugException();
			brett.setze(z * 3 + s, GEGNER);
			if (brett.istBeendet())
				throw new IllegalerZugException(); // die Partie war schon zu Ende
		}
		// Spielphase: immer der Zug mit der höchsten Bewertung, kein Zufall
		int feld = lerner.besterZug(brett, ICH, false);
		brett.setze(feld, ICH);
		return new Zug(feld / 3, feld % 3);
	}

	/**
	 * Lernt durch Partien gegen sich selbst, bis die Abbruchbedingung erfüllt ist. Die
	 * Abbruchbedingung wird vor jeder Partie einmal abgefragt (eine Iteration = eine Partie).
	 */
	@Override
	public boolean trainieren(IAbbruchbedingung abbruchbedingung) {
		while (!abbruchbedingung.abbruch())
			lerner.spieleLernpartie();
		return true;
	}

	@Override
	public void speichereWissen(String name) throws IOException {
		try (PrintWriter aus = new PrintWriter(Files.newBufferedWriter(Paths.get(name), StandardCharsets.UTF_8))) {
			lerner.getBewertung().speichere(aus);
		}
	}

	@Override
	public void ladeWissen(String name) throws IOException {
		try (BufferedReader ein = Files.newBufferedReader(Paths.get(name), StandardCharsets.UTF_8)) {
			lies(ein);
		}
	}

	private void lies(BufferedReader ein) throws IOException {
		String kopf = ein.readLine();
		if (kopf == null)
			throw new IOException("leere Datei");
		Bewertungsfunktion b;
		if (kopf.startsWith("NETZ ")) {
			b = NeuronalesNetz.lies(kopf, ein);
		} else if (kopf.startsWith("TABELLE ")) {
			b = new Wertetabelle(Double.parseDouble(kopf.substring(8).trim()));
			b.lade(ein);
		} else {
			throw new IOException("unbekanntes Format: " + kopf);
		}
		TDLerner neu = new TDLerner(b, STARTWERT);
		neu.setEpsilon(lerner.getEpsilon());
		neu.setDiskont(lerner.getDiskont());
		lerner = neu;
	}

	/** Zugriff auf den Lernprozess (Parameter, Bewertungsfunktion), z. B. für Auswertungen. */
	public TDLerner getLerner() {
		return lerner;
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
