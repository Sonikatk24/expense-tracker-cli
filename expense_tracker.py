"""Command-line expense tracker backed by SQLite."""
import argparse
import sqlite3
import sys
from datetime import date

CATEGORIES = ["food", "travel", "rent", "bills", "shopping", "health", "education", "other"]


def connect(path="expenses.db"):
    conn = sqlite3.connect(path)
    conn.execute(
        """CREATE TABLE IF NOT EXISTS expenses(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               spent_on TEXT NOT NULL,
               category TEXT NOT NULL,
               amount REAL NOT NULL CHECK(amount > 0),
               note TEXT DEFAULT '')"""
    )
    return conn


def add_expense(conn, amount, category, note="", spent_on=None):
    if amount <= 0:
        raise ValueError("amount must be greater than zero")
    category = category.lower()
    if category not in CATEGORIES:
        raise ValueError(f"category must be one of: {', '.join(CATEGORIES)}")
    spent_on = spent_on or date.today().isoformat()
    cur = conn.execute(
        "INSERT INTO expenses(spent_on, category, amount, note) VALUES (?,?,?,?)",
        (spent_on, category, amount, note),
    )
    conn.commit()
    return cur.lastrowid


def list_expenses(conn, month=None):
    sql = "SELECT id, spent_on, category, amount, note FROM expenses"
    params = ()
    if month:
        sql += " WHERE substr(spent_on,1,7)=?"
        params = (month,)
    return conn.execute(sql + " ORDER BY spent_on, id", params).fetchall()


def summary_by_category(conn, month=None):
    sql = "SELECT category, ROUND(SUM(amount),2), COUNT(*) FROM expenses"
    params = ()
    if month:
        sql += " WHERE substr(spent_on,1,7)=?"
        params = (month,)
    sql += " GROUP BY category ORDER BY SUM(amount) DESC"
    return conn.execute(sql, params).fetchall()


def monthly_totals(conn):
    return conn.execute(
        "SELECT substr(spent_on,1,7) AS m, ROUND(SUM(amount),2) FROM expenses GROUP BY m ORDER BY m"
    ).fetchall()


def format_summary(rows):
    total = sum(r[1] for r in rows)
    lines = [f"{'Category':<12}{'Total (INR)':>12}{'Count':>7}{'Share':>8}"]
    for cat, amt, cnt in rows:
        lines.append(f"{cat:<12}{amt:>12.2f}{cnt:>7}{(amt / total * 100):>7.1f}%")
    lines.append(f"{'TOTAL':<12}{total:>12.2f}")
    return "\n".join(lines)


def main(argv=None):
    p = argparse.ArgumentParser(description="Simple expense tracker")
    p.add_argument("--db", default="expenses.db")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="add an expense")
    a.add_argument("amount", type=float)
    a.add_argument("category")
    a.add_argument("--note", default="")
    a.add_argument("--date", default=None, help="YYYY-MM-DD (default: today)")

    l = sub.add_parser("list", help="list expenses")
    l.add_argument("--month", help="YYYY-MM")

    s = sub.add_parser("summary", help="category-wise summary")
    s.add_argument("--month", help="YYYY-MM")

    sub.add_parser("monthly", help="total per month")

    args = p.parse_args(argv)
    conn = connect(args.db)
    try:
        if args.cmd == "add":
            new_id = add_expense(conn, args.amount, args.category, args.note, args.date)
            print(f"Added expense #{new_id}")
        elif args.cmd == "list":
            for r in list_expenses(conn, args.month):
                print(f"#{r[0]:<3} {r[1]}  {r[2]:<10} {r[3]:>9.2f}  {r[4]}")
        elif args.cmd == "summary":
            rows = summary_by_category(conn, args.month)
            print(format_summary(rows) if rows else "No expenses found.")
        elif args.cmd == "monthly":
            for m, t in monthly_totals(conn):
                print(f"{m}  {t:>10.2f}")
    except ValueError as err:
        print(f"Error: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
