# CLAUDE.md

Uni project for the module "Projekte und Fallstudien in der Wirtschaftsinformatik: Business
Intelligence + Machine Learning" (Prof. Dr. Jürgen Priemer, Westfälische Hochschule, WS 2026/27).
All deliverables (paper, slides, code comments, figure labels) are in **German**. Talk to the user
in English unless they switch.

## The exam

- **Form:** Hausarbeit (80 % of the grade) plus a presentation (20 %), in a group of up to three,
  same grade for everyone.
- **Presentation:** Friday 11.12.2026, **20–25 minutes in total** for the whole group.
- **Two parts:** Part I Data Mining (done, `teil1_datamining/`) and Part II Bestärkendes Lernen /
  Reinforcement Learning (done, `teil2_reinforcement/`; the second task turned out to be RL, not
  BI). The prof said it does not matter whether part II goes into the same paper or a separate
  one; we use **separate papers**, one per folder.
- **Part II deadline:** 11.1.2027, 8:30 (mail or GitHub). Part II deliverables are a paper of about
  5–10 pages and an Eclipse project with a short usage guide. No presentation is mentioned in the
  part II task sheet.
- **Submission:** by mail to the prof or as a GitHub repository. We chose a GitHub repo
  (private). Nothing is pushed yet.
- Source: `material/0_OrganisatorischesUndPruefungsleistung.pdf`.

## Confirmed by the prof (13.11.2026)

- **Python and Jupyter Notebook are completely fine** instead of KNIME/RapidMiner.

Still unknown: Mustergliederung, page limit, submission deadline, and whether code listings plus
notebook screenshots satisfy "Screenshots zu dem in Teil d) durchgeführten Prozess".

## Part 1: Data Mining task (done)

Task sheet: `material/Aufgabenstellung_DataMining.pdf`. Predict `TARGET_BETRUG` (ja/nein) for
online-shop orders; 30,000 labelled training rows, 20,000 unlabelled rows. The data is the
DATA-MINING-CUP 2005.

- a) Analyse the target attribute; what makes mining harder?
- b) Explain `ANUMMER_01`..`_10`, say why the layout is bad, reshape if possible.
- c) Three different suitable methods, 20 % test holdout, confusion matrix, precision, recall,
  accuracy, comment on results, try an improvement.
- d) Pick the best method, predict the 20,000 rows, use the improvement from c).
- e) Short paper, screenshots of the part-d process, presentation.

### Results (all numbers come from `ergebnisse/`, never type them from memory)

- a) 1,746 of 30,000 are fraud (5.8 %). "Always nein" gets 94.2 % accuracy.
- b) The columns are the shopping basket in wide form, 85.6 % NULL. Reshaped to a long table and
  basket features (first digit of the article number is *assumed* to be a product group). A
  per-article fraud rate (target encoding) was tested and does not help.
- c) Four stages: 1 Basis, 2 Schwellenwert, 3 Ausgleich, 4 Ausgleich + Schwellenwert.
  **Key finding: the tuned threshold alone is enough; class weights / oversampling add nothing.**
  All three methods end up within noise (test AUC about 0.74, precision about 20 %, recall 35–40 %).
- d) Random Forest without class weights, threshold 0.12: 2,246 of 20,000 flagged.

### Decisions for part 1 (do not silently change these)

- **Tool:** Python only (scikit-learn, imbalanced-learn), fixed seed 42.
- **Methods:** logistic regression, Random Forest, neural network (sklearn `MLPClassifier`). A
  single decision tree was dropped as a method because it is the same family as the forest; one
  shallow tree remains as an illustration only.
- **No test-set peeking:** parameters, thresholds and model choice come from 5-fold CV on the 80 %
  training part. The test set is only for the final numbers.
- **Threshold criterion:** maximum F1, because the task gives no cost matrix.
- **Model choice rule:** variants within 0.005 CV-F1 of the best count as equivalent; among those
  the highest CV-AUC wins. This rule was fixed after seeing the numbers; the paper must not claim
  it was set in advance.
- **Neural network:** trained to convergence, no `early_stopping` (its criterion is validation
  accuracy, which is flat at 94 %). With oversampling it needs a stronger alpha (10 instead of 1).
- **Honesty rule:** every claim in paper and slides must be backed by code in the repo. The first
  draft claimed experiments that did not exist; do not repeat that.
- **Part d documentation:** code listings with real output in the text, plus notebook screenshots
  in the appendix.
- **Slides:** Slidev, Catppuccin Mocha (dark) is the user's choice; a light Latte variant exists as
  a fallback for projectors. The paper uses light figures.
- **Repo contents:** from `material/` only the task sheet and the two data CSVs are tracked;
  lecture slides are copyrighted and git-ignored.

## Part 2: Reinforcement Learning task (done)

Task sheet: `material/2_Teilaufgabe_ReinforcementLearning.pdf`; lecture chapter
`material/7_BestaerkendesLernen.pdf`; Javadoc of the framework in `material/doc/`. Build a purely
self-learning Tic-Tac-Toe player **in Java** on top of the prof's `TicTacToe.jar`: class must be
called `Spieler`, implement `ILernenderSpieler`, live in `tictactoe.spieler.<group abbreviation>`,
play both X and O, preferably use a neural network. **Minimax/alpha-beta, game trees and strategy
rules are forbidden.** The program may only know the legal moves and when/how a game ends.

### Solution

- TD learning of a state-value function over afterstates in self-play (`TDLerner`), as the lecture
  suggests for Tic-Tac-Toe. Target for the position a player left behind = minus the value of the
  opponent's best move (off-policy, like Q-learning); gamma = 1.
- Own MLP in plain Java, no framework (`NeuronalesNetz`: 27 inputs own/opponent/empty, 72 hidden,
  1 output, tanh, online backprop, learning rate 0.01). Epsilon 0.5 during training, greedy in play.
- The board is encoded relative to the mover, so one network plays both colours.
- `Wertetabelle` (tabular TD) exists only as a comparison for the paper.
- `new Spieler(name)` loads the shipped net `wissen.txt` (1,000,000 self-play games, seed 1);
  `Spieler.untrainiert(name, seed)` gives an untrained one.

### Results (from `teil2_reinforcement/ergebnisse/`, never type from memory)

- Losses against a random opponent (mean of 5 seeds): untrained 13.4 % as X / 40.9 % as O; after
  200,000 games 0 % / 0.5 %; after 1,000,000 games 0 % / 0 %.
- `Vollpruefung` enumerates every opponent move sequence: untrained loses 367 lines, 4.4 after
  200,000 games, 0 after 1,000,000 for all 5 seeds. The shipped net is unbeatable.
- The table variant is unbeatable after 20,000 games; the net needs 25–50 times as many.
- Exploration is the key parameter: epsilon 0.1 stays weak for every network size.

### Decisions for part 2 (do not silently change these)

- **The prof's jar is incomplete:** it lacks `TicTacToe`, `Farbe`, `Zug`, `Spielfeld`,
  `Spielstand`, `IllegalerZugException`, `AbbruchNachIterationen`, `AbbruchNachZeit`. We rebuilt
  them from the Javadoc in a separate source folder `rahmen_ersatz/`. Delete that folder once a
  complete jar is available. The player itself uses only `Farbe`, `Zug`, `IllegalerZugException`
  and the interfaces, and keeps its own board.
- **One-move evaluation only:** the player scores the positions it can reach with one move; moves
  that end the game get their rule value (+1 win, 0 draw). Nothing deeper, no opponent replies.
- **`Vollpruefung` and `Zustandszaehler` walk the game tree, but only as measuring tools** in the
  `auswertung` subpackage. The player must never call them. Keep that separation visible.
- **Package name `gruppex` is a placeholder** until the group abbreviation is known.
- **Honest parameter statement:** epsilon 0.3 looked slightly better than 0.5 at 200,000 games in
  the parameter study; the paper says so and does not claim 0.5 is optimal.
- Sources in the paper are cited from memory of well-known works (Sutton & Barto, Watkins & Dayan,
  Tesauro, Mnih, Silver, Rumelhart); the task sheet requires the group to verify them.

## Repository layout

```
teil1_datamining/
  ausfuehren.sh            runs the whole analysis into ergebnisse/ (a few minutes)
  analyse/                 Python: features.py, modelle.py, stil.py, 01..05 scripts, notebook
  ergebnisse/              generated figures, CSVs, logs, prediction files
  ausarbeitung/            main.tex -> ausarbeitung.pdf, screenshots/ for the appendix
  praesentation/           slides.md (Slidev), style.css, components/Bild.vue, both PDFs
teil2_reinforcement/
  ausfuehren.sh            build, train the shipped net, run all measurements (about 20 minutes)
  TicTacToeGruppeX/        Eclipse project (.project, .classpath, bauen.sh)
    lib/TicTacToe.jar        the prof's jar (incomplete)
    rahmen_ersatz/           stand-ins for the classes missing from the jar
    src/tictactoe/spieler/gruppex/             Spieler, TDLerner, NeuronalesNetz, Wertetabelle,
                                               Bewertungsfunktion, Brett, wissen.txt
    src/tictactoe/spieler/gruppex/auswertung/  Wettkampf, Training, Lernnachweis,
                                               Parameterstudie, Vollpruefung, Zustandszaehler
  ergebnisse/              CSVs and logs (protokoll_*.txt)
  ausarbeitung/            main.tex -> ausarbeitung.pdf (plots read the CSVs via pgfplots)
material/                prof's files (mostly untracked), shared by both parts
.venv/                   Python environment for part 1 (repo root)
```

## Commands

```sh
# Part 1 (run from teil1_datamining/)
./ausfuehren.sh                                   # full analysis + notebook execution + HTML export
cd praesentation && node screenshots.mjs          # notebook screenshots for the paper appendix
cd ausarbeitung && latexmk -pdf -interaction=nonstopmode -jobname=ausarbeitung main.tex
cd praesentation && ./kopiere_bilder.sh           # figures for both slide themes (re-runs training)
cd praesentation && npm run export                # praesentation.pdf (dark) + praesentation_hell.pdf

# Part 2 (run from teil2_reinforcement/)
TicTacToeGruppeX/bauen.sh                         # javac into TicTacToeGruppeX/bin
./ausfuehren.sh                                   # training + all measurements -> ergebnisse/
cd ausarbeitung && latexmk -pdf -interaction=nonstopmode -jobname=ausarbeitung main.tex
```

Python lives in `.venv/` at the repo root (`../.venv/bin/python` from part 1). Java: JDK 27 is
installed locally, `bauen.sh` compiles with `--release 25` (the prof uses JDK 25).

## Working rules for this repo

- **Regenerate, don't hand-edit.** If an analysis changes, re-run that part's `ausfuehren.sh`, then
  update the hard-coded numbers. Part 1: `ausarbeitung/main.tex`, `praesentation/slides.md`,
  `README.md` (the results table in the paper is read from `ergebnisse/c_testergebnisse.tex`).
  Part 2: `ausarbeitung/main.tex` (tables and text; the plots update themselves) and `README.md`.
- Part 2: `protokoll_wettkampf.txt` uses the prof's unseeded `Zufallsspieler`, so its numbers
  change on every run; the paper quotes them. All other part 2 results are seeded.
- Part 2: do not run `bauen.sh` while a measurement is running (it deletes `bin/`).
- If hyperparameters change, `02_parameterwahl.py` prints whether `modelle.py` matches the grid
  winners ("in modelle.py eingetragen: ja/NEIN").
- After building, look at the rendered PDFs (paper and slides), not just the build exit code.
- In slides, use `<Bild name="..." />` for figures so both themes work.
- Commit only when the user asks.

## Open items

1. **Incomplete jar:** ask the prof for (or re-download) the complete `TicTacToe.jar`, then delete
   `rahmen_ersatz/` and re-run the part 2 measurements against the real framework.
2. **Group abbreviation** for the Java package (`gruppex`) and **names and Matrikelnummern**
   (`\gruppe` in both `main.tex`, the title slide, the three READMEs).
3. **Verify the literature references** in the part 2 paper (required by the task sheet footnote).
4. **Presentation:** it is unclear whether part II must be presented on 11.12.2026. The existing
   deck (23 slides) covers only part I and already fills the 20–25 minutes. Ask the prof.
5. **Lecture chapter 5** (`material/5_ueberwachtesLernen_v64033.pdf`) is a truncated download
   (exactly 8 MiB, unreadable). The part 1 paper cites the lecture three times (`\cite{skript}`);
   these are unverified. Re-download and check.
6. **AI-use declaration:** neither paper has one. The part 2 task sheet allows AI use but makes the
   group responsible for checking statements and naming original sources.
7. **Uncommitted work:** the folder move and all of part 2 (13.11.2026). No GitHub remote exists.
8. Part 1 unknowns: Mustergliederung, page limit, deadline, whether listings plus notebook
   screenshots count as "Screenshots zu dem in Teil d) durchgeführten Prozess".
