import numpy as np


def run_numpy(rows):
    values = np.array([r["stars"] for r in rows])
    print("\n--- NumPy ---")
    print("shape:", values.shape)
    print(f"среднее: {values.mean():.2f}, максимум: {values.max()}")

    above_average = values[values > values.mean()]
    print("значений выше среднего:", len(above_average))

    table = np.array([[r["stars"], r["forks"]] for r in rows])
    print("форма таблицы:", table.shape)
    print("первые 3 строки (stars, forks):")
    print(table[:3, :2])
