from typing import List, Protocol, TypeVar


class Comparable(Protocol):
    def __le__(self, other: object) -> bool: ...


T = TypeVar("T", bound=Comparable)


def find_in_range(items: List[T], low: T, high: T) -> List[T]:
    return [x for x in items if low <= x <= high]


if __name__ == "__main__":
    operands_int = [-200, -128, -42, 0, 15, 95, 127, 155, 300]
    res_int = find_in_range(operands_int, -128, 127)
    print(f"int (8-бітні операнди [-128; 127]): {res_int}")

    accuracy_scores = [45.5, 64.0, 78.2, 85.0, 91.5, 99.0]
    res_float = find_in_range(accuracy_scores, 75.0, 95.0)
    print(f"float (точність [75.0%; 95.0%]): {res_float}")

    binary_nibbles = ["0001", "0011", "0101", "1000", "1010", "1111"]
    res_str = find_in_range(binary_nibbles, "0011", "1010")
    print(f"str (тетради ['0011'; '1010']): {res_str}")