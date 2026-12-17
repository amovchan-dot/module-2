import math
from typing import List


class RevolutionFigure:
    def __init__(self, name: str, radius: float, height: float):
        self.name = name
        self.radius = radius
        self.height = height

    def volume(self) -> float:
        return 0.0

    def show_info(self) -> str:
        return (
            f"[Фігура обертання] {self.name}: r = {self.radius}, h = {self.height}"
        )


class Cone(RevolutionFigure):
    def __init__(self, radius: float, height: float, name: str = "Конус"):
        super().__init__(name, radius, height)

    def slant_height(self) -> float:
        return math.hypot(self.radius, self.height)

    def volume(self) -> float:
        return (1 / 3) * math.pi * (self.radius ** 2) * self.height

    def show_info(self) -> str:
        v = self.volume()
        v_bin = bin(int(round(v)))[2:]
        return (
            f"[Конус] {self.name}: r = {self.radius}, h = {self.height}, "
            f"твірна l = {self.slant_height():.2f}, V = {v:.2f} (ціла ч. у 2-ій СЧ: {v_bin})"
        )


if __name__ == "__main__":
    figures: List[RevolutionFigure] = [
        RevolutionFigure("Абстрактна фігура обертання", 3.0, 5.0),
        Cone(radius=3.0, height=4.0, name="Конус (базовий приклад)"),
        Cone(radius=5.0, height=12.0, name="Конус (варіант для тренажера)"),
    ]

    print("=== Дані про об'єкти ієрархії (Фігури обертання -> Конус) ===")
    for i, fig in enumerate(figures, start=1):
        print(f"{i}. {fig.show_info()}")