package tictactoe.spieler;

/** Abbruch nach einer festen Zeit. ERSATZKLASSE, nach dem Javadoc nachgebaut. */
public class AbbruchNachZeit implements IAbbruchbedingung {
	private final long ende;

	public AbbruchNachZeit(int zeitInSekunden) {
		this.ende = System.currentTimeMillis() + 1000L * zeitInSekunden;
	}

	@Override
	public boolean abbruch() {
		return System.currentTimeMillis() >= ende;
	}
}
