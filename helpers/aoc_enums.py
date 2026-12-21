from enum import Enum


class AocDay(Enum):
    Day00 = 0
    Day01 = 1
    Day02 = 2
    Day03 = 3
    Day04 = 4
    Day05 = 5
    Day06 = 6
    Day07 = 7
    Day08 = 8
    Day09 = 9
    Day10 = 10
    Day11 = 11
    Day12 = 12
    Day_n = 99

    # Deprecated for 2025
    # Day13 = 13
    # Day14 = 14
    # Day15 = 15
    # Day16 = 16
    # Day17 = 17
    # Day18 = 18
    # Day19 = 19
    # Day20 = 20
    # Day21 = 21
    # Day22 = 22
    # Day23 = 23
    # Day24 = 24
    # Day25 = 25


class AocInputType(Enum):
    Sample = 0
    Data = 1


class AocPart(Enum):
    Part_1 = 1
    Part_2 = 2
