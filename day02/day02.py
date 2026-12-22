from enum import Enum
from typing import ClassVar, Literal

from helpers.aoc_base import AocDataBase, AocDay, solution


class WayPoints(Enum):
    RED = 0
    ORANGE = 1
    YELLOW = 2
    GREEN = 3
    BLUE = 4
    VIOLET = 5
    COUNT = 6


class WayPointProgram:
    str_to_wp_map: ClassVar[dict[str, WayPoints]] = {
        "r": WayPoints.RED,
        "o": WayPoints.ORANGE,
        "y": WayPoints.YELLOW,
        "g": WayPoints.GREEN,
        "b": WayPoints.BLUE,
        "v": WayPoints.VIOLET,
    }

    def __init__(self, program: str):
        self.waypoints = [WayPointProgram.str_to_wp_map[x] for x in program]
        self.current_position = WayPoints.RED

    def process_waypoint(self, wp: WayPoints) -> int:
        diff = wp.value - self.current_position.value
        self.current_position = wp
        if diff <= 0:
            return diff + WayPoints.COUNT.value
        else:
            return diff

    def process_waypoints(self):
        steps = 0
        for wp in self.waypoints:
            steps += self.process_waypoint(wp)
        return steps

    def farthest_travel_with_rearrange(self):
        qty_map = {
            WayPoints.RED: 0,
            WayPoints.ORANGE: 0,
            WayPoints.YELLOW: 0,
            WayPoints.GREEN: 0,
            WayPoints.BLUE: 0,
            WayPoints.VIOLET: 0,
        }
        for wp in self.waypoints:
            qty_map[wp] += 1

        dist = 0
        self.current_position = WayPoints.RED

        if qty_map[WayPoints.RED] > 0:
            dist += 6 * qty_map[WayPoints.RED]
        if qty_map[WayPoints.VIOLET] > 0:
            dist += self.process_waypoint(WayPoints.VIOLET) + (qty_map[WayPoints.VIOLET] - 1) * 6
            self.current_position = WayPoints.VIOLET
        if qty_map[WayPoints.BLUE] > 0:
            dist += self.process_waypoint(WayPoints.BLUE) + (qty_map[WayPoints.BLUE] - 1) * 6
            self.current_position = WayPoints.BLUE
        if qty_map[WayPoints.GREEN] > 0:
            dist += self.process_waypoint(WayPoints.GREEN) + (qty_map[WayPoints.GREEN] - 1) * 6
            self.current_position = WayPoints.GREEN
        if qty_map[WayPoints.YELLOW] > 0:
            dist += self.process_waypoint(WayPoints.YELLOW) + (qty_map[WayPoints.YELLOW] - 1) * 6
            self.current_position = WayPoints.YELLOW
        if qty_map[WayPoints.ORANGE] > 0:
            dist += self.process_waypoint(WayPoints.ORANGE) + (qty_map[WayPoints.ORANGE] - 1) * 6
            self.current_position = WayPoints.ORANGE
        return dist


class AocDay02(AocDataBase):
    @solution(1)
    def solution_part_1(self):
        return self.program.process_waypoints()

    @solution(2)
    def solution_part_2(self):
        return self.program.farthest_travel_with_rearrange()

    def __init__(self, input_type: Literal["data", "sample"] = "data", separator: str = "\n"):
        file_path = f"day02/{input_type}.txt"
        super().__init__(day=AocDay.Day02, file_path=file_path, separator=separator)
        self.program = WayPointProgram(self.raw_input_data[0].strip())
