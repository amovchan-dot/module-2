from typing import Generic, TypeVar

T = TypeVar("T", int, float, complex)
U = TypeVar("U", int, float, complex)


class NumberPair(Generic[T, U]):
    def __init__(self, first: T, second: U, label: str = "Пара"):
        self.first: T = first
        self.second: U = second
        self.label: str = label

    def get_types(self) -> str:
        return f"({type(self.first).__name__}, {type(self.second).__name__})"

    def sum_values(self):
        return self.first + self.second

    def __str__(self) -> str:
        return f"{self.label}: [{self.first}, {self.second}] | типи: {self.get_types()}"


if __name__ == "__main__":
    pair_1: NumberPair[int, float] = NumberPair(8, 87.5, "Бітність / Точність (%)")
    print(pair_1, f"| сума = {pair_1.sum_values()}")

    pair_2: NumberPair[float, int] = NumberPair(4.25, 10, "Час (с) / Бал")
    print(pair_2, f"| сума = {pair_2.sum_values()}")

    pair_3: NumberPair[int, complex] = NumberPair(15, 2 + 3j, "Операнд / Коефіцієнт")
    print(pair_3, f"| сума = {pair_3.sum_values()}")