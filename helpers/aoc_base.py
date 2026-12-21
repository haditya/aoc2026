from abc import ABC, abstractmethod
from functools import wraps
from typing import Literal

from helpers.aoc_enums import AocDay
from helpers.aoc_logger import get_aoc_logger


class AocDataBase(ABC):
    @property
    @abstractmethod
    def solution_part_1(self):
        pass

    @property
    @abstractmethod
    def solution_part_2(self):
        pass

    def __init__(self, day: AocDay, file_path: str, separator: str = "\n"):
        self.day = day
        self.logger = get_aoc_logger(day, tag=self.__class__.__name__)
        self.file_path = file_path
        self.separator = separator
        self.raw_input_data = self._load_input()

    def _load_input(self):
        filename = self.file_path
        with open(filename, "r") as file:
            data = file.read().split(self.separator)
        return data


def solution(part: Literal[1, 2]):
    if part not in (1, 2):
        raise ValueError("part must be 1 or 2")

    def decorator(func):
        @wraps(func)
        def wrapper(self):
            self.logger.info(f"Solving part {part}.")
            return func(self)

        return property(wrapper)

    return decorator
