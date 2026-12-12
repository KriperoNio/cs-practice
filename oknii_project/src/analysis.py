from pathlib import Path

from load_data import load_rows

ROOT = Path(__file__).resolve().parent.parent


def main():
    rows = load_rows()
    total = 0
    frameworks = {}
    for row in rows:
        total += row["stars"]
        name = row["framework"]
        frameworks[name] = frameworks.get(name, 0) + row["stars"]

    leader = max(frameworks, key=frameworks.get)

    years = {}
    for row in rows:
        year = row["created_at"][5:7]  # Р±РµСЂС‘Рј РјРµСЃСЏС† РІРјРµСЃС‚Рѕ РіРѕРґР°
        years[year] = years.get(year, 0) + 1

    print("РЎС‚СЂРѕРє РІ С„Р°Р№Р»Рµ:", len(rows))
    print("РћР±С‰РµРµ С‡РёСЃР»Рѕ Р·РІС‘Р·Рґ:", total)
    print("РЎР°РјС‹Р№ РїРѕРїСѓР»СЏСЂРЅС‹Р№ С„СЂРµР№РјРІРѕСЂРє:", leader)
    print("Р§РёСЃР»Рѕ РїСЂРѕРµРєС‚РѕРІ РїРѕ РіРѕРґР°Рј:", years)


if __name__ == "__main__":
    main()
