"""問い合わせの一覧を表示する。

python3 app.py            すべて
python3 app.py chat       チャットだけ（mail, phone も選べる）
"""
import csv
import sys
from pathlib import Path

HEADING = "問い合わせ一覧"
DATA = Path(__file__).parent / "data" / "inquiries.csv"


def load(path=DATA):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def title(rows):
    return f"{HEADING}（{len(rows)}件）"


def summary(rows):
    counts = {}
    for row in rows:
        counts[row["channel"]] = counts.get(row["channel"], 0) + 1
    return "内訳: " + "、".join(f"{name} {count}件" for name, count in counts.items())


def render(rows, channel=None):
    shown = [row for row in rows if channel in (None, row["channel"])]
    lines = [title(shown)]
    for row in shown:
        lines.append(f"{row['received']}  {row['channel']:<5}  {row['subject']}")

    lines.append(summary(shown))
    return "\n".join(lines)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print(render(load(), sys.argv[1] if len(sys.argv) > 1 else None))
