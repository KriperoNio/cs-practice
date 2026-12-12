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
    save(fig, ax, "by_year.png", "Р§РёСЃР»Рѕ СЃРѕР·РґР°РЅРЅС‹С… РїСЂРѕРµРєС‚РѕРІ РїРѕ РіРѕРґР°Рј", "Р“РѕРґ", "РџСЂРѕРµРєС‚РѕРІ")


def bar_by_framework(rows):
    totals = {}
    for r in rows:
        totals[r["framework"]] = totals.get(r["framework"], 0) + r["stars"]
    items = sorted(totals.items(), key=lambda i: -i[1])
    fig, ax = plt.subplots()
    ax.bar([i[0] for i in items], [i[1] for i in items])
    save(
        fig, ax, "by_framework.png", "РЎСѓРјРјР° Р·РІС‘Р·Рґ РїРѕ С„СЂРµР№РјРІРѕСЂРєР°Рј", "Р¤СЂРµР№РјРІРѕСЂРє", "Р—РІС‘Р·РґС‹"
    )


def histogram(rows):
    fig, ax = plt.subplots()
    ax.hist([r["stars"] for r in rows], bins=40, edgecolor="white")
    save(
        fig,
        ax,
        "histogram.png",
        "Р Р°СЃРїСЂРµРґРµР»РµРЅРёРµ Р·РІС‘Р·Рґ РїРѕ РїСЂРѕРµРєС‚Р°Рј",
        "Р—РІС‘Р·РґС‹",
        "РљРѕР»РёС‡РµСЃС‚РІРѕ РїСЂРѕРµРєС‚РѕРІ",
    )


def scatter_stars_forks(rows):
    fig, ax = plt.subplots()
    ax.scatter([r["forks"] for r in rows], [r["stars"] for r in rows], s=10, alpha=0.4)
    save(fig, ax, "scatter.png", "Р—РІС‘Р·РґС‹ Рё С„РѕСЂРєРё РїСЂРѕРµРєС‚РѕРІ", "Р¤РѕСЂРєРё", "Р—РІС‘Р·РґС‹")


def make_charts(rows):
    CHARTS.mkdir(exist_ok=True)
    line_by_year(rows)
    bar_by_framework(rows)
    histogram(rows)
    scatter_stars_forks(rows)
