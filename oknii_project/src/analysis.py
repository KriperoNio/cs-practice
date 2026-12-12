from pathlib import Path

from charts import make_charts
from load_data import load_rows
from numpy_part import run_numpy

ROOT = Path(__file__).resolve().parent.parent


def mean(values):
    return sum(values) / len(values)


def group_values(rows, key, field):
    groups = {}
    for row in rows:
        groups.setdefault(key(row), []).append(row[field])
    return groups


def by_framework(row):
    return row["framework"]


def by_year(row):
    return row["created_at"][:4]


def total_by(rows, key, field):
    return {name: sum(vals) for name, vals in group_values(rows, key, field).items()}


def count_by(rows, key):
    groups = {}
    for row in rows:
        name = key(row)
        groups[name] = groups.get(name, 0) + 1
    return groups


def best(result):
    return max(result.items(), key=lambda item: item[1])


def build_answers(rows):
    total_stars = sum(r["stars"] for r in rows)
    avg_stars = mean([r["stars"] for r in rows])
    totals = total_by(rows, by_framework, "stars")
    counts = count_by(rows, by_framework)
    years = count_by(rows, by_year)
    leader, leader_value = best(totals)

    lines = [
        f"Строк в файле: {len(rows)}",
        f"Общее число звёзд: {total_stars:,}",
        f"Среднее число звёзд на проект: {avg_stars:.1f}",
        f"Самый популярный фреймворк (по сумме звёзд): {leader} ({leader_value:,} звёзд)",
        "",
        "Звёзды по фреймворкам:",
    ]
    for name, value in sorted(totals.items(), key=lambda i: -i[1]):
        lines.append(f"  {name}: {value:,} звёзд, {counts[name]} проектов")
    lines += ["", "Число созданных проектов по годам:"]
    lines += [f"  {year}: {n}" for year, n in sorted(years.items())]
    lines += ["", "Сравнение Flutter и React Native:"]
    for name in ("Flutter", "React Native"):
        lines.append(f"  {name}: {totals[name]:,} звёзд, "
                     f"в среднем {totals[name] / counts[name]:.0f} на проект")
    lines += ["", "Средние звёзды на проект (посчитано программой: звёзды / проекты):"]
    for name, value in sorted(totals.items(), key=lambda i: -i[1]):
        lines.append(f"  {name}: {value / counts[name]:.0f}")
    return "\n".join(lines)


def main():
    rows = load_rows()
    text = build_answers(rows)
    print(text)
    out = ROOT / "results" / "answers.txt"
    out.parent.mkdir(exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    run_numpy(rows)
    make_charts(rows)
    return rows


if __name__ == "__main__":
    main()
