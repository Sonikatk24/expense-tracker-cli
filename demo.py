"""Seeds sample data (fixed random seed) and writes results/results.txt."""
import random
from expense_tracker import connect, add_expense, summary_by_category, monthly_totals, format_summary

random.seed(42)
conn = connect(":memory:")
ranges = {"food": (80, 450), "travel": (40, 600), "rent": (6000, 6000), "bills": (300, 1500),
          "shopping": (200, 2500), "health": (100, 900), "education": (200, 1800), "other": (50, 400)}
for month in ("2026-09", "2026-10", "2026-11"):
    add_expense(conn, 6000, "rent", "Monthly rent", f"{month}-01")
    for _ in range(25):
        cat = random.choice([c for c in ranges if c != "rent"])
        lo, hi = ranges[cat]
        add_expense(conn, round(random.uniform(lo, hi), 2), cat, "sample", f"{month}-{random.randint(2, 28):02d}")

out = ["Sample data: 78 expenses over Sep-Nov 2026 (generated, seed=42)\n",
       "== Summary for 2026-11 ==", format_summary(summary_by_category(conn, "2026-11")),
       "\n== Monthly totals (INR) =="]
out += [f"{m}  {t:>10.2f}" for m, t in monthly_totals(conn)]
open("results/results.txt", "w").write("\n".join(out) + "\n")
print("\n".join(out))
