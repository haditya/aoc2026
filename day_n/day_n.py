from helpers.aoc_base import AocDataBase, AocDay


class AocDay_n(AocDataBase):
    @property
    def solution_part_1(self):
        super().solution_part_1

    @property
    def solution_part_2(self):
        super().solution_part_2

    def __init__(self, input_type: str = "data", separator: str = "\n"):
        file_path = f"day02/{input_type}.txt"
        super().__init__(day=AocDay.Day_n, file_path=file_path, separator=separator)
