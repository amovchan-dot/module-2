from typing import List


class University:
    def __init__(self, name: str, city: str, guide_version: str = "BIN-TUTOR v1.0"):
        self.name = name
        self.city = city
        self.guide_version = guide_version

    def show_info(self) -> str:
        return (
            f"[Університет] {self.name} (м. {self.city}) | "
            f"Використовуваний посібник: {self.guide_version}"
        )


class Faculty(University):
    def __init__(self, name: str, city: str, faculty_name: str, students_count: int):
        super().__init__(name, city)
        self.faculty_name = faculty_name
        self.students_count = students_count

    def show_info(self) -> str:
        return (
            f"[Факультет] {self.faculty_name} ({self.name}) | "
            f"Студентів на курсі: {self.students_count} | ПЗ: {self.guide_version}"
        )


class Department(Faculty):
    def __init__(
        self,
        name: str,
        city: str,
        faculty_name: str,
        students_count: int,
        dept_name: str,
        lab_room: str,
    ):
        super().__init__(name, city, faculty_name, students_count)
        self.dept_name = dept_name
        self.lab_room = lab_room

    def show_info(self) -> str:
        return (
            f"[Кафедра] {self.dept_name} ({self.faculty_name}) | "
            f"Лабораторія: {self.lab_room} | Модулів: 8/16/32-біт ({self.guide_version})"
        )


if __name__ == "__main__":
    objects: List[University] = [
        University("Національний технічний університет", "Київ"),
        Faculty("Національний технічний університет", "Київ", "ФІОТ", 420),
        Department(
            "Національний технічний університет",
            "Київ",
            "ФІОТ",
            420,
            "Кафедра інформаційних систем",
            "ауд. 304",
        ),
    ]

    print("=== Дані про об'єкти ієрархії (Університет -> Факультет -> Кафедра) ===")
    for i, obj in enumerate(objects, start=1):
        print(f"{i}. {obj.show_info()}")