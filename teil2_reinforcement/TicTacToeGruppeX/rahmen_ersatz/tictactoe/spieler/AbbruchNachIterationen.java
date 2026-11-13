package tictactoe.spieler;

/** Abbruch nach einer festen Zahl von Aufrufen. ERSATZKLASSE, nach dem Javadoc nachgebaut. */
public class AbbruchNachIterationen implements IAbbruchbedingung {
	private final int anzahlIterationen;
	private int zaehler;

	public AbbruchNachIterationen(int anzahlIterationen) {
		this.anzahlIterationen = anzahlIterationen;
	}

	@Override
	public boolean abbruch() {
		return zaehler++ >= anzahlIterationen;
	}
}
