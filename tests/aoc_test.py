import itertools
from typing import Literal

import pytest

from day01.day01 import AocDay01

# from day02.day02 import AocDay02
# from day03.day03 import AocDay03
# from day04.day04 import AocDay04
# from day05.day05 import AocDay05
# from day06.day06 import AocDay06
# from day07.day07 import AocDay07
# from day08.day08 import AocDay08
# from day09.day09 import AocDay09
from helpers.aoc_enums import AocDay, AocInputType, AocPart
from helpers.aoc_logger import get_aoc_logger

input_map = {
    AocDay.Day01: AocDay01,
    # AocDay.Day02: AocDay02,
    # AocDay.Day03: AocDay03,
    # AocDay.Day04: AocDay04,
    # AocDay.Day05: AocDay05,
    # AocDay.Day06: AocDay06,
    # AocDay.Day07: AocDay07,
    # AocDay.Day08: AocDay08,
    # AocDay.Day09: AocDay09,
}


input_part = {
    AocPart.Part_1: "Part_1",
    AocPart.Part_2: "Part_2",
}


def get_input_type(input_enum: AocInputType) -> Literal["data", "sample"]:
    return "data" if input_enum == AocInputType.Data else "sample"


@pytest.mark.parametrize(
    "day_enum, input_enum, part",
    itertools.product(input_map.keys(), AocInputType.__members__.values(), input_part.keys()),
)
def test_aoc_days(day_enum: AocDay, input_enum: AocInputType, part: AocPart):
    day_class = input_map[day_enum]
    day_instance = day_class(input_type=get_input_type(input_enum))
    logger = get_aoc_logger(day_enum, tag="Test")
    logger.info(f"Testing {day_enum.name} with {input_enum.name} for {part.name}")
    logger.info(f"Solution: {getattr(day_instance, f'solution_{input_part[part].lower()}')}")
