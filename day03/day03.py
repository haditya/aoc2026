from enum import Enum
from typing import Literal

from helpers.aoc_base import AocDataBase, AocDay, solution


class GridType(Enum):
    GROUND = 0
    TREE = 1


class ForestGrid:
    def __init__(self, raw_input: list[str]):
        self.grid: dict[tuple[int, int], GridType] = {}
        self.max_row_idx = len(raw_input) - 1
        self.max_col_idx = len(raw_input[0].strip()) - 1
        for row_idx, row in enumerate(raw_input):
            for col_idx, col in enumerate(row.strip()):
                self.grid[(col_idx, row_idx)] = GridType.TREE if col == "#" else GridType.GROUND

    def is_square_at_grid_of_length(self, grid_loc: tuple[int, int], side_length: int):
        if self.grid[grid_loc] == GridType.GROUND:
            return False
        else:
            next_vertex_bottom = grid_loc[0] + side_length, grid_loc[1]
            next_vertex_right = grid_loc[0], grid_loc[1] + side_length
            next_vertex_corner = grid_loc[0] + side_length, grid_loc[1] + side_length
            check_corners = (
                self.grid[next_vertex_bottom] == GridType.TREE
                and self.grid[next_vertex_right] == GridType.TREE
                and self.grid[next_vertex_corner] == GridType.TREE
            )
            return check_corners

    def count_squares_at_grid(self, grid_loc: tuple[int, int]):

        count = 0
        max_side_len = min(self.max_col_idx - grid_loc[0], self.max_row_idx - grid_loc[1])
        for side_len in range(1, max_side_len + 1, 1):
            if self.is_square_at_grid_of_length(grid_loc, side_len):
                count += 1
        return count

    def count_squares(self, rotated=False):
        count = 0
        for grid_loc in self.grid:
            count += self.count_rotated_squares_at_grid(grid_loc) if rotated else self.count_squares_at_grid(grid_loc)
        return count

    def is_square_at_grid_of_euclidean_len(self, grid_loc: tuple[int, int], side_length: tuple[int, int]):
        if self.grid[grid_loc] == GridType.GROUND:
            return False
        else:
            next_vertex_clockwise_1 = grid_loc[0] + side_length[0], grid_loc[1] + side_length[1]
            next_vertex_clockwise_2 = (
                grid_loc[0] + side_length[0] - side_length[1],
                grid_loc[1] + side_length[1] + side_length[0],
            )
            next_vertex_clockwise_3 = (grid_loc[0] - side_length[1], grid_loc[1] + side_length[0])

            for vertex in [next_vertex_clockwise_1, next_vertex_clockwise_2, next_vertex_clockwise_3]:
                if vertex not in self.grid:
                    return False
            check_corners = (
                self.grid[next_vertex_clockwise_1] == GridType.TREE
                and self.grid[next_vertex_clockwise_2] == GridType.TREE
                and self.grid[next_vertex_clockwise_3] == GridType.TREE
            )
            return check_corners

    def count_rotated_squares_at_grid(self, grid_loc: tuple[int, int]):
        count = 0
        max_col_len, max_row_len = self.max_col_idx - grid_loc[0], self.max_row_idx - grid_loc[1]

        for row_len in range(0, max_row_len + 1, 1):
            for col_len in range(1, max_col_len + 1, 1):
                if self.is_square_at_grid_of_euclidean_len(grid_loc, (col_len, row_len)):
                    count += 1
        return count


class AocDay03(AocDataBase):
    @solution(1)
    def solution_part_1(self):
        return self.forest.count_squares()

    @solution(2)
    def solution_part_2(self):
        return self.forest.count_squares(True)

    def __init__(self, input_type: Literal["data", "sample"] = "data", separator: str = "\n"):
        file_path = f"day03/{input_type}.txt"
        super().__init__(day=AocDay.Day02, file_path=file_path, separator=separator)
        self.forest = ForestGrid(self.raw_input_data)
