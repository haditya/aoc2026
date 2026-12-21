from typing import Literal

from helpers.aoc_base import AocDataBase, AocDay, solution


class BoxId:
    def __init__(self, box_id: str):
        self.box_id = int(box_id)
        self.qty = 1

    def increment_qty(self):
        self.qty += 1


class AocDay01(AocDataBase):
    @solution(1)
    def solution_part_1(self):
        qty_map = [(self.box_ids[x].box_id, self.box_ids[x].qty) for x in self.box_ids]
        qty_map.sort(key=lambda x: x[1])
        return qty_map[-1][0] * qty_map[-2][0] * qty_map[-3][0]

    @solution(2)
    def solution_part_2(self):
        qty_map = [(self.box_ids[x].box_id, self.box_ids[x].qty) for x in self.box_ids]
        qty_map.sort(key=lambda x: x[1])
        return qty_map[0][0] * qty_map[1][0] * qty_map[2][0]

    def __init__(self, input_type: Literal["data", "sample"] = "data", separator: str = "\n"):
        file_path = f"day01/{input_type}.txt"
        super().__init__(day=AocDay.Day01, file_path=file_path, separator=separator)
        self.box_ids: dict[int, BoxId] = {}

        for _box_id in self.raw_input_data:
            box_id = int(_box_id.strip())
            if box_id in self.box_ids:
                self.box_ids[box_id].increment_qty()
            else:
                self.box_ids[box_id] = BoxId(_box_id)
