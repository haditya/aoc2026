from typing import Literal

from helpers.aoc_base import AocDataBase, AocDay, solution


class AocDay_n(AocDataBase):
    @solution(1)
    def solution_part_1(self):
        pass

    @solution(2)
    def solution_part_2(self):
        pass

    def __init__(self, input_type: Literal["data", "sample"] = "data", separator: str = "\n"):
        file_path = f"day_n/{input_type}.txt"
        super().__init__(day=AocDay.Day_n, file_path=file_path, separator=separator)
