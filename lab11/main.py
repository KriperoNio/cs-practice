import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path(__file__).parent / Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

# Задание 1-2
figure, axis = plt.subplots(figsize=(8, 4))
axis.plot(days, visitors, marker="", linewidth=2, color="blue")
axis.set_title("Посещения библиотеки за неделю")
axis.set_xlabel("День недели")
axis.set_ylabel("Посетители, чел.")
axis.grid(True)
figure.tight_layout()
figure.savefig(charts / "01_library.png")
plt.close(figure)

figure, axis = plt.subplots(figsize=(8, 4))
bars = axis.bar(courses, students, color="orange")
axis.bar_label(bars)
axis.set_title("Запись на факультативы")
axis.set_xlabel("Факультатив")
axis.set_ylabel("Студенты, чел.")
axis.set_ylim(0, 40)
figure.tight_layout()
figure.savefig(charts / "02_courses.png")
plt.close(figure)