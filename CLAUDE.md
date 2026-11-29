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
  5–10 pages and an Eclipse project with a short usage guide.
- **One presentation covers both parts** (`praesentation/` at the repo root); see the section
  "Presentation" below. Group: Jan Osing (the user), Henning Franzen, Jonas Schierhold.
- **Submission:** by mail to the prof or as a GitHub repository. We chose a GitHub repo
  (private); remote `origin` is `git@github.com:JanUwU42/uni-machine-learning.git`.
- Source: `material/0_OrganisatorischesUndPruefungsleistung.pdf`.

## Confirmed by the prof

- 13.11.2026: **Python and Jupyter Notebook are completely fine** instead of KNIME/RapidMiner.
- 13.11.2026: part II may go into the same paper or a separate one.
- Part II **must be presented** as well (user, 29.11.2026).
- Late November 2026: the jar lacks the framework classes on purpose; the prof then uploaded
  their Java sources (`material/tictactoe/`).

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
- c) Four stages: 1 Basis, 2 Schwellenwert, 3 Ausgleich, 4 Ausgleich + Schwellenwert, plus the
  lecture's undersampling as a comparison (12 variants).
  **Key finding: the tuned threshold alone is enough; class weights, oversampling and
  undersampling add nothing.** All three methods end up within noise (test AUC about 0.74,
  precision about 20 %, recall 35–40 %). Stage 2 Random Forest: test F1 0.272; undersampling
  variants with tuned threshold: test F1 0.228–0.271; RF CV-AUC 0.751 without, 0.738 at 1:1.
- d) Random Forest without class weights, threshold 0.12: 2,246 of 20,000 flagged.
- Paper: `teil1_datamining/ausarbeitung/ausarbeitung.pdf`, 21 pages (18 + 3 appendix).

### Decisions for part 1 (do not silently change these)

- **Tool:** Python only (scikit-learn, imbalanced-learn), fixed seed 42.
- **Methods:** logistic regression, Random Forest, neural network (sklearn `MLPClassifier`). A
  single decision tree was dropped as a method because it is the same family as the forest; one
  shallow tree remains as an illustration only.
- **No test-set peeking:** parameters, thresholds and model choice come from 5-fold CV on the 80 %
  training part. The test set is only for the final numbers.
- **Undersampling comparison (added 29.11.2026):** the lecture (ch. 5.4, printed Folien 229–241) treats
  unbalanced fraud data with undersampling only, so `03_training.py` also runs it for all three
  methods (40 %, 20 %, 10 % of regular orders kept, and 1:1) with unchanged hyperparameters. It is
  a comparison next to the four stages, not a fifth stage. Result: none of the 12 variants beats
  stage 2, AUC drops as data is removed; the variants are candidates in the model choice and the
  choice did not change (`c_undersampling.csv/.tex`).
- **Threshold criterion:** maximum F1, because the task gives no cost matrix.
- **Model choice rule:** variants within 0.005 CV-F1 of the best count as equivalent; among those
  the highest CV-AUC wins. This rule was fixed after seeing the numbers; the paper must not claim
  it was set in advance. The AUC gap to logistic regression (0.0004) is below seed noise, so paper
  and slides say openly that the three methods are equivalent and the forest is chosen for
  practical reasons. Do not present the rule as proof that the forest is better.
- **Score in the prediction file** is floored to four decimals (not rounded), so that score and
  ja/nein always agree with the threshold.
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
- Tournament against the prof's unseeded `Zufallsspieler` (2,000 games, run of 29.11.2026):
  losses 827 before training, 6 after 200,000 games.
- Paper: `teil2_reinforcement/ausarbeitung/ausarbeitung.pdf`, 12 pages including title and
  contents (task asks for about 5–10).

### Decisions for part 2 (do not silently change these)

- **The prof's jar is incomplete on purpose:** it lacks `TicTacToe`, `Farbe`, `Zug`, `Spielfeld`,
  `Spielstand`, `IllegalerZugException`, `AbbruchNachIterationen`, `AbbruchNachZeit`. The prof
  uploaded their sources (`material/tictactoe/`); unchanged copies of these eight files sit in the
  source folder `rahmen_quelltext/`. Do not edit them. All measurements were re-run against them
  on 29.11.2026; every seeded result was identical to the earlier run. The player itself uses only
  `Farbe`, `Zug`, `IllegalerZugException` and the interfaces, and keeps its own board.
- Framework facts: the real `TicTacToe` takes the stone colour from `spieler.getFarbe()`, returns
  `null` for a draw and also after any exception, and the prof's own `Wettkampf` calls `getName()`
  on that result (NullPointerException on a drawn debug game; our copy handles it).
- **One-move evaluation only:** the player scores the positions it can reach with one move; moves
  that end the game get their rule value (+1 win, 0 draw). Nothing deeper, no opponent replies.
- **`Vollpruefung` and `Zustandszaehler` walk the game tree, but only as measuring tools** in the
  `auswertung` subpackage. The player must never call them. Keep that separation visible.
- **Package name `tictactoe.spieler.osfrsch`**, built from the surnames Osing, Franzen, Schierhold
  like the task sheet's example `mamusch`. The group has no name; the user's idea
  "uni-machine-learning" is not a legal Java package name (hyphens). Eclipse project:
  `TicTacToeOsfrsch`.
- **Honest parameter statement:** epsilon 0.3 looked slightly better than 0.5 at 200,000 games in
  the parameter study; the paper says so and does not claim 0.5 is optimal.
- Sources in the paper are cited from memory of well-known works (Sutton & Barto, Watkins & Dayan,
  Tesauro, Mnih, Silver, Rumelhart); the task sheet requires the group to verify them.

## Presentation (both parts, done)

`praesentation/slides.md`, 26 slides. The per-slide budgets in the notes sum to 22:35 (Jan 7:00,
Henning 7:50, Jonas 7:45), but a review found slides 11, 15, 20 and 24 under-budgeted for their
text, so **treat the 25-minute limit as tight** until someone has timed a rehearsal.

| Speaker | Slides | Content |
|---|---|---|
| Jan | 1–9 | title, agenda, part I problem, **tool slide (4: Python + Jupyter, why not KNIME)**, a), b), setup, stage 1, the two improvement measures |
| Henning | 10–17 | stage 2, stages 3/4 + undersampling, assessment, model choice, process and result, part I conclusion, part II task, RL basics |
| Jonas | 18–26 | table vs. network, solution overview, evaluation and move choice, learning process (code), proof of learning, exhaustive check, problems/extensions, overall conclusion, thanks |

- Speaker notes (German) carry a time budget per slide, the handover sentences, and on the last
  slide prepared answers to likely questions, grouped by speaker.
- The user asked for three parts of roughly equal length: Jan starts with part I, Jonas does
  mostly part II, Henning a bit of both. Keep that split when editing.
- **The user's editor reformats `slides.md` on save** and inserts a blank line after `---`. That
  breaks per-slide frontmatter (it then renders as slide text). Therefore: **no per-slide
  frontmatter**; only the headmatter at the top of the file. The last slide is centred with a
  wrapper `<div class="h-full flex flex-col items-center justify-center text-center">`.
- Raw HTML tables in slides need `<tbody>` (otherwise Vue warns).
- **Animations (added 29.11.2026, deliberately few because time is tight):** global
  `transition: slide-left`; `v-motion` entrances on the title and the class chain (slide 19, no
  click needed); click reveals on slides 5 (underline 94,2 %), 8, 10, 20 (board: position, then
  values, then chosen move), 21 (code line highlighting, 4 clicks), 23, 25. Eleven clicks in
  total; the notes carry `[click]` markers. The PDF export shows the final state of each slide
  and stays at 26 pages.
- Part II figures (`rl_lernkurve`, `rl_verlustfolgen`) come from `bilder_teil2.py`, which reuses
  `teil1_datamining/analyse/stil.py`. The class overview and the board are plain HTML/CSS
  (`.klassen`, `table.brett` in `style.css`).
- After any change: `npm run export`, check the page count (26) and look at the changed slides.

## Repository layout

```
teil1_datamining/
  ausfuehren.sh            runs the whole analysis into ergebnisse/ (a few minutes)
  analyse/                 Python: features.py, modelle.py, stil.py, 01..05 scripts, notebook
  ergebnisse/              generated figures, CSVs, logs, prediction files
  ausarbeitung/            main.tex -> ausarbeitung.pdf, screenshots/ for the appendix
teil2_reinforcement/
  ausfuehren.sh            build, train the shipped net, run all measurements (about 20 minutes)
  TicTacToeOsfrsch/        Eclipse project (.project, .classpath, bauen.sh)
    lib/TicTacToe.jar        the prof's jar (incomplete)
    rahmen_quelltext/        the prof's sources of the classes missing from the jar (unchanged)
    src/tictactoe/spieler/osfrsch/             Spieler, TDLerner, NeuronalesNetz, Wertetabelle,
                                               Bewertungsfunktion, Brett, wissen.txt
    src/tictactoe/spieler/osfrsch/auswertung/  Wettkampf, Training, Lernnachweis,
                                               Parameterstudie, Vollpruefung, Zustandszaehler
  ergebnisse/              CSVs and logs (protokoll_*.txt)
  ausarbeitung/            main.tex -> ausarbeitung.pdf (plots read the CSVs via pgfplots)
praesentation/           one deck for both parts: slides.md (Slidev), style.css,
                         components/Bild.vue, bilder_teil2.py, kopiere_bilder.sh, both PDFs
material/                prof's files (mostly untracked), shared by both parts. Also holds BI
                         lecture decks (`2_Reporting.ppt`, `3_OLAP.ppt`) that no task uses, the
                         unreadable old chapter 5 and a duplicate of the part II task sheet
.venv/                   Python environment for part 1 (repo root)
```

## Commands

```sh
# Part 1 (run from teil1_datamining/)
./ausfuehren.sh                                   # full analysis + notebook execution + HTML export
cd ausarbeitung && latexmk -pdf -interaction=nonstopmode -jobname=ausarbeitung main.tex

# Part 2 (run from teil2_reinforcement/)
TicTacToeOsfrsch/bauen.sh                         # javac into TicTacToeOsfrsch/bin
./ausfuehren.sh                                   # training + all measurements -> ergebnisse/
cd ausarbeitung && latexmk -pdf -interaction=nonstopmode -jobname=ausarbeitung main.tex

# Presentation (run from praesentation/)
./kopiere_bilder.sh                               # all figures, both themes (re-runs part 1 training)
../.venv/bin/python bilder_teil2.py ../teil2_reinforcement/ergebnisse public/bilder_hell   # part 2 only (BETRUG_STIL=mocha -> public/bilder)
npm run export                                    # praesentation.pdf (dark) + praesentation_hell.pdf
node screenshots.mjs                              # notebook screenshots for the part 1 paper appendix
```

If `npm run export` fails with a missing browser, run `npx playwright install chromium`.

Python lives in `.venv/` at the repo root (`../.venv/bin/python` from part 1). Java: the prof's jar needs **JDK 25 or newer** (class-file version 69); JDK 27 is
installed locally, `bauen.sh` compiles with `--release 25` (the prof uses JDK 25).

## Working rules for this repo

- **Regenerate, don't hand-edit.** If an analysis changes, re-run that part's `ausfuehren.sh`, then
  update the hard-coded numbers. Part 1: `ausarbeitung/main.tex`, `README.md` (the tables of test
  results and undersampling are read from `ergebnisse/c_testergebnisse.tex` and
  `c_undersampling.tex`).
  Part 2: `ausarbeitung/main.tex` (tables and text; the plots update themselves) and `README.md`.
  Both parts: `praesentation/slides.md` holds hard-coded numbers from both `ergebnisse/` folders.
- Part 2: `protokoll_wettkampf.txt` uses the prof's unseeded `Zufallsspieler`, so its numbers
  change on every run; the paper quotes them. All other part 2 results are seeded.
- Part 2: do not run `bauen.sh` while a measurement is running (it deletes `bin/`).
- If hyperparameters change, `02_parameterwahl.py` prints whether `modelle.py` matches the grid
  winners ("in modelle.py eingetragen: ja/NEIN").
- After building, look at the rendered PDFs (paper and slides), not just the build exit code.
- In slides, use `<Bild name="..." />` for figures so both themes work.
- Commit only when the user asks.

## Open items

1. **Matrikelnummern** are still `000000` in `\gruppe` of both `main.tex`; the user adds them
   later. Names are in (title slide, both papers, three READMEs).
2. **Rehearsal:** nobody has timed the presentation; the per-slide times are estimates.
3. **Verify the literature references** in the part 2 paper (required by the task sheet footnote).
4. **AI-use declaration:** neither paper has one. The part 2 task sheet allows AI use but makes the
   group responsible for checking statements and naming original sources.
5. Everything is committed and pushed as of 29.11.2026. Commit and push only
   when the user asks.
6. Part 1 unknowns: Mustergliederung, page limit, deadline, whether listings plus notebook
   screenshots count as "Screenshots zu dem in Teil d) durchgeführten Prozess".

## Closed (for reference)

- Lecture chapter 5 (`material/5_UeberwachtesLernenNeu_v51209.pdf`) was checked on 29.11.2026.
  The part 1 paper's lecture citations carry slide numbers: F1 for unbalanced data (Folie 59), key
  columns (Folie 47), cost/benefit cut-off (Folie 81), undersampling (Folien 239–241). Cite the slide number printed on the slide, not the PDF page (they differ by 2–3 in the later part). The claim
  about attributes with many values was reworded, because the lecture says it only about keys.
  The lecture covers decision trees, Random Forest, logistic regression, naive Bayes, neural
  networks and SVM, so all three of our methods are lecture methods.
- Incomplete jar: resolved with the prof's sources, see part 2 decisions.
- Full part 1 pipeline (`ausfuehren.sh` + `kopiere_bilder.sh`) was re-run on 29.11.2026 after the
  undersampling change: apart from the new undersampling files, no result file changed.
- Independent review on 29.11.2026 (three reviewers: part 1, part 2, slides): no leakage, no bug in
  the learning code, no rule violation in the player. Fixed afterwards: wrong numbers (SMOTE AUC,
  two rounded ranges), the undersampling slide citation, the JDK version in the part 2 README,
  silent fallback when `wissen.txt` is missing (now a message on stderr), `auswahl.json` now
  carries `undersampling` so part d cannot silently build the wrong model, and several overstated
  claims in both papers and the slides were toned down. Deliberately not changed: shell scripts
  stay Unix-only (README says so); `MINDERJAEHRIG` and `ARTIKEL_DOPPELT` are features without
  effect and remain in the 61.
