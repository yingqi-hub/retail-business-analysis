# Final Validation Report

**Validation date:** 2026-07-14  
**Scope:** strict pre-release review from the repository root, including a clean-room copy with dependencies installed from `requirements.txt`.

## Release verdict

The code, analytical outputs, SQL, Notebook, charts, links, and portfolio narratives are technically reproducible and internally consistent. The project is suitable for a GitHub portfolio **only after the repository owner decides how to handle the supplied data files and confirms their licence/redistribution rights**. A code-and-aggregate-output release is recommended if those rights cannot be confirmed.

## Execution evidence

- Raw CSV SHA-256 before and after rebuilding: `58FB59C63089E564D835E4AABE19D371757DE1137A5BF1888243AE386C4B7A97` (unchanged).
- Cleaning rebuilt 9,994 processed rows from 9,994 source rows; zero rows were removed.
- SQLite was rebuilt with 9,994 rows.
- All eight SQL files ran successfully; 11 SQL statements were executed in total.
- SQL and Python reconciled to: sales $2,297,200.86; profit $286,397.02; margin 12.47%; 5,009 orders; $458.61 average order value; $57.18 average profit per order.
- Notebook code cells executed sequentially with counts `[1, 2, 3, 4, 5, 6]` and no cell errors.
- Four PNG charts were regenerated and visually inspected; no clipping, blank charts, or unreadable labels were found.
- The same workflow passed both in an isolated clean-room copy and in the actual project root.

## Results of the 20 requested checks

1. **Project structure — Passed.** `data`, `database`, `docs`, `images`, `notebooks`, `reports`, `sql`, and `src` have distinct purposes and contain relevant files.
2. **Raw data preservation — Passed.** The raw CSV remained byte-for-byte unchanged before and after rebuilding.
3. **Relative paths — Passed.** Publishable code derives the repository root from `__file__` or the Notebook working directory; no local absolute path is embedded.
4. **Data-cleaning script — Passed.** `src/data_cleaning.py` ran successfully from the project root.
5. **Processed-data regeneration — Passed.** `data/processed/retail_orders.csv` was recreated with 9,994 rows and UTF-8 output.
6. **SQLite regeneration — Passed.** `database/retail_analysis.db` and its analytical indexes were recreated.
7. **All SQL files — Passed.** Files `01` through `08` executed without SQLite errors.
8. **SQL/README/report reconciliation — Passed.** Executive SQL results match Python evidence, `kpi_summary.csv`, README, and reports at their documented rounding precision.
9. **Notebook sequential execution — Passed.** Six code cells executed in order with no error outputs.
10. **Chart regeneration — Passed.** All four referenced charts were recreated and visually reviewed.
11. **`requirements.txt` completeness — Passed after fix.** It covers all direct third-party imports and declares `ipykernel` for Notebook execution.
12. **README links — Passed.** Six local image/file links were checked; none are broken.
13. **Empty files and unfinished draft markers — Passed after fix.** No empty publishable files or unfinished draft markers remain.
14. **Absolute paths — Passed.** No Windows, macOS, or Linux user-home path appears in publishable files.
15. **Secrets and personal machine information — Passed with data caveat.** No API keys, passwords, tokens, email addresses, or local usernames were detected in code or documents. The supplied dataset itself contains customer names and geographic/address-like fields; see the release exclusions below.
16. **Large files — Passed.** No publishable file exceeds 50 MB. The largest project file is the 3.42 MB SQLite database.
17. **`.gitignore` — Passed after fix.** It covers Python/Jupyter caches, virtual environments, environment files, logs, Codex metadata, `work/`, and `outputs/`.
18. **Commercial conclusions — Passed.** Key claims reconcile to generated evidence, and discount findings are explicitly described as associative rather than causal.
19. **Resume figures — Passed.** Record, order, customer, product, loss, SQL-module, and chart counts match the analysis.
20. **Interview material — Passed.** KPI values, findings, limitations, and methodological descriptions match the implemented project.

## Problems fixed during this review

1. `src/run_analysis.py` previously regenerated an unexecuted Notebook. It now generates, executes, and saves the Notebook using `nbformat`, `nbclient`, and `ipykernel`.
2. Notebook cells previously relied on automatic ID insertion. Stable cell IDs are now written explicitly for forward compatibility with future `nbformat` releases.
3. README previously instructed users to run a `jupyter notebook` command without declaring the full Notebook server package. The workflow now executes the Notebook through `python src/run_analysis.py`, and README reflects that reproducible command.
4. Removed unused direct `numpy` and `sqlite3` imports and removed the unnecessary direct NumPy requirement; NumPy remains installed transitively through pandas/matplotlib.
5. `.gitignore` was expanded to exclude `.agents/`, `.codex/`, `outputs/`, test coverage files, and logs.
6. Replaced the unfinished README author prompt with final disclosure text and clarified the MIT copyright holder.

## Items that remain unverifiable

- The supplied CSV did not include authoritative provenance, licence, or redistribution terms. Public redistribution cannot be approved from the available evidence.
- Customer names, cities, states, and postal codes appear in the supplied data. They resemble a standard sample dataset, but their privacy status cannot be proven from the file alone.
- Causal impact of discounts cannot be verified from observational order data.
- The managed workspace prevents writing to the existing `.git` directory, so `git status`, staging, commit creation, and a true `git check-ignore` run could not be completed here. `.gitignore` coverage was verified by rule inspection instead.
- Remote publication is handled separately from this validation report and should be confirmed from the repository history after release.

## Files not recommended for public GitHub upload

Always exclude these local/tool artefacts; they are covered by `.gitignore`:

- `.agents/`
- `.codex/`
- `outputs/`
- `work/`, including temporary dependencies and clean-room validation copies
- `src/__pycache__/` and other Python/Jupyter caches
- the current protected/partial `.git/` directory (repair or recreate locally; never copy it as project content)

Do not publish the following until data licence and privacy/redistribution rights are confirmed:

- `data/raw/sample_superstore.csv`
- `data/processed/retail_orders.csv`
- `database/retail_analysis.db`
- `notebooks/retail_business_analysis.ipynb` because its saved outputs display customer names

The source code, SQL, aggregate reports, README, documentation, and aggregate charts do not expose local credentials and are suitable for publication.

## Recommended first commit

After removing/recreating the protected partial `.git` directory locally and deciding which data files may be published:

```bash
git init
git add .
git status
git commit -m "feat: add reproducible retail business analysis portfolio"
```

Before `git add .`, update `.gitignore` with the four data/notebook paths above if redistribution rights remain unconfirmed.
