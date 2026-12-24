# Expense Tracker CLI

> A command-line app to record daily expenses and see where the money goes.

## About

Add expenses with a category, date and note, then list them or get a category-wise and month-wise summary. Data is stored in a local SQLite database, so nothing needs to be installed beyond Python.

## Features

- Add, list and summarise expenses from the terminal
- Category-wise summary with percentage share
- Month-wise totals
- Input validation (positive amounts, known categories)
- Unit tests with an in-memory database

## Tech stack

Python 3, SQLite (`sqlite3`), `argparse`, `unittest`

## Project structure

```text
expense-tracker-cli/
├── expense_tracker.py   # CLI + database logic
├── demo.py              # seeds sample data and writes results/results.txt
├── tests/test_tracker.py
└── results/results.txt
```

## How to run

```bash
python expense_tracker.py add 250 food --note "Lunch"
python expense_tracker.py add 1200 bills --date 2026-11-05
python expense_tracker.py list --month 2026-11
python expense_tracker.py summary
python expense_tracker.py monthly
```
Use `--db other.db` to keep a separate database. Categories: food, travel, rent, bills, shopping, health, education, other.

## Results

Output of `python demo.py` on generated sample data (78 expenses, seed 42). The data is generated, not real spending.

**Program output**

![Program output - screenshot](results/output-screenshot.png)

<details>
<summary>Text version of the output</summary>

```text
Sample data: 78 expenses over Sep-Nov 2026 (generated, seed=42)

== Summary for 2026-11 ==
Category     Total (INR)  Count   Share
rent             6000.00      1   33.9%
education        4090.35      5   23.1%
shopping         2896.34      2   16.3%
health           1859.56      3   10.5%
other            1259.11      6    7.1%
food             1179.88      7    6.7%
travel            437.82      2    2.5%
TOTAL           17723.06

== Monthly totals (INR) ==
2026-09    18991.74
2026-10    18886.15
2026-11    17723.06
```

</details>

## Tests

```bash
python -m unittest discover -s tests
```

## Notes and limitations

- Amounts are treated as rupees (INR) in the report text; the app does not do currency conversion.

## Possible improvements

- Export to CSV
- Monthly budget limits with alerts
- Charts with matplotlib

## Author

Sonika T K - [@Sonikatk24](https://github.com/Sonikatk24)

## License

MIT License. See [LICENSE](LICENSE).
