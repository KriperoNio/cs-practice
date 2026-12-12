from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

CHARTS = Path(__file__).resolve().parent.parent / "charts"


def save(fig, ax, name, title, xlabel, ylabel):
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    fig.savefig(CHARTS / name, dpi=160, bbox_inches="tight")
    plt.close(fig)


def line_by_year(rows):
    years = sorted({r["created_at"][:4] for r in rows})
    fig, ax = plt.subplots(figsize=(10, 5))
    for fw in sorted({r["framework"] for r in rows}):
        counts = {y: 0 for y in years}
        for r in rows:
            if r["framework"] == fw:
                counts[r["created_at"][:4]] += 1
        ax.plot(
            [int(y) for y in years], [counts[y] for y in years], marker="o", label=fw
        )
    ax.legend()
    save(fig, ax, "by_year.png", "Число созданных проектов по годам", "Год", "Проектов")


def bar_by_framework(rows):
    totals = {}
    for r in rows:
        totals[r["framework"]] = totals.get(r["framework"], 0) + r["stars"]
    items = sorted(totals.items(), key=lambda i: -i[1])
    fig, ax = plt.subplots()
    ax.bar([i[0] for i in items], [i[1] for i in items])
    ax.set_ylim(bottom=0)
    save(
        fig, ax, "by_framework.png", "Сумма звёзд по фреймворкам", "Фреймворк", "Звёзды"
    )


def histogram(rows):
    fig, ax = plt.subplots()
    ax.hist([r["stars"] for r in rows], bins=40, edgecolor="white")
    save(
        fig,
        ax,
        "histogram.png",
        "Распределение звёзд по проектам",
        "Звёзды",
        "Количество проектов",
    )


def scatter_stars_forks(rows):
    fig, ax = plt.subplots()
    ax.scatter([r["forks"] for r in rows], [r["stars"] for r in rows], s=10, alpha=0.4)
    save(fig, ax, "scatter.png", "Звёзды и форки проектов", "Форки", "Звёзды")


def make_charts(rows):
    CHARTS.mkdir(exist_ok=True)
    line_by_year(rows)
    bar_by_framework(rows)
    histogram(rows)
    scatter_stars_forks(rows)
