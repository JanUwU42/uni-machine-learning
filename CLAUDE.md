# CLAUDE.md

Uni project for the module "Projekte und Fallstudien in der Wirtschaftsinformatik: Business
Intelligence + Machine Learning" (Prof. Dr. Jürgen Priemer, Westfälische Hochschule, WS 2026/27).
All deliverables (paper, slides, code comments, figure labels) are in **German**. Talk to the user
in English unless they switch.

## The exam

- **Form:** Hausarbeit (80 % of the grade) plus a presentation (20 %), in a group of up to three,
  same grade for everyone.
- **Presentation:** Friday 11.12.2026, **20–25 minutes in total** for the whole group.
- **Two parts:** Künstliche Intelligenz / Data Mining (done, see below) and Business Intelligence
  (task uploaded by the prof on 13.11.2026, **not started, not yet in `material/`**). Both parts may
  go into one paper and one presentation.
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

### Decisions (do not silently change these)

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

## Repository layout

```
ausfuehren.sh            runs the whole analysis into ergebnisse/ (a few minutes)
analyse/
  features.py              loading, feature engineering, ANUMMER reshaping (class Aufbereitung)
  modelle.py               the three pipelines, chosen hyperparameters (PARAMETER)
  stil.py                  plot style; BETRUG_STIL=mocha switches to the dark palette
  01_exploration.py        parts a and b
  02_parameterwahl.py      part c: parameter grid, SMOTE/undersampling comparison, seed stability
  03_training.py           part c: four stages, test results, model choice -> auswahl.json
  04_vorhersage.py         part d: prediction files
  05_prozessdiagramm.py    process diagram for part d
  betrug_vorhersage.ipynb  part d as an executed notebook
ergebnisse/              generated figures, CSVs, logs (protokoll_*.txt), prediction files
ausarbeitung/            main.tex -> ausarbeitung.pdf, screenshots/ for the appendix
praesentation/           slides.md (Slidev), style.css, components/Bild.vue, both PDFs
material/                prof's files (mostly untracked)
```

## Commands

```sh
./ausfuehren.sh                                   # full analysis + notebook execution + HTML export
cd praesentation && node screenshots.mjs          # notebook screenshots for the paper appendix
cd ausarbeitung && latexmk -pdf -interaction=nonstopmode -jobname=ausarbeitung main.tex
cd praesentation && ./kopiere_bilder.sh           # figures for both slide themes (re-runs training)
cd praesentation && npm run export                # praesentation.pdf (dark) + praesentation_hell.pdf
```

Python lives in `.venv/` (`.venv/bin/python`); scripts take data and output paths as arguments.

## Working rules for this repo

- **Regenerate, don't hand-edit.** If the analysis changes, re-run `ausfuehren.sh`, then update the
  numbers in `ausarbeitung/main.tex`, `praesentation/slides.md` and `README.md`. These three hold
  hard-coded numbers and must stay consistent with `ergebnisse/`. The results table in the paper is
  read from `ergebnisse/c_testergebnisse.tex` automatically.
- If hyperparameters change, `02_parameterwahl.py` prints whether `modelle.py` matches the grid
  winners ("in modelle.py eingetragen: ja/NEIN").
- After building, look at the rendered PDFs (paper and slides), not just the build exit code.
- In slides, use `<Bild name="..." />` for figures so both themes work.
- Commit only when the user asks.

## Open items

1. **Business Intelligence task:** get the new task file into `material/`, read it, then plan. The
   current deck (23 slides) already fills the 20–25 minutes, so the Data Mining part of the
   presentation must be cut once BI is added. `material/Fahrradkauf_Dataset_CSV/` is an unrelated
   lecture example unless the BI task says otherwise.
2. **Names and Matrikelnummern** are placeholders in `ausarbeitung/main.tex` (`\gruppe`), the title
   slide in `praesentation/slides.md` and `README.md`.
3. **Lecture chapter 5** (`material/5_ueberwachtesLernen_v64033.pdf`) is a truncated download
   (exactly 8 MiB, unreadable). The paper cites the lecture three times (`\cite{skript}`: F1 for
   unbalanced data, key columns, threshold by cost/benefit); these are unverified. Re-download and
   check, and check which methods the lecture covers.
4. **AI-use declaration:** the paper has none; the user must check the university's rules.
5. **Uncommitted work:** the review fixes of 13.11.2026 (method swap, four stages, new scripts,
   rewritten paper and slides) are not committed. No GitHub remote exists yet.
6. Rehearse the presentation; speaker notes are split across three speakers in `slides.md`.
