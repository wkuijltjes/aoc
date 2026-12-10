from enum import StrEnum

from input09 import input
from input09test import (
    fully_repaired_large_test_input,
    fully_repaired_medium_test_input,
    large_test_input,
    medium_test_input,
    repaired_large_test_input,
    repaired_medium_test_input,
    small_test_input,
)


class CellType(StrEnum):
    OBSTRUCTION = "#"
    DAMAGE = "."
    VERTICAL = "|"
    HORIZONTAL = "-"
    BELOW_RIGHT = "F"
    BELOW_LEFT = "7"
    ABOVE_RIGHT = "L"
    ABOVE_LEFT = "J"


class Direction(StrEnum):
    ABOVE = "above"
    BELOW = "below"
    LEFT = "left"
    RIGHT = "right"


ALLOWED_CONNECTIONS_PER_DIRECTION: dict[CellType | None, set[Direction]] = {
    CellType.OBSTRUCTION: set(),
    CellType.DAMAGE: {Direction.ABOVE, Direction.BELOW, Direction.LEFT, Direction.RIGHT},
    CellType.VERTICAL: {Direction.ABOVE, Direction.BELOW},
    CellType.HORIZONTAL: {Direction.LEFT, Direction.RIGHT},
    CellType.BELOW_RIGHT: {Direction.ABOVE, Direction.LEFT},
    CellType.BELOW_LEFT: {Direction.ABOVE, Direction.RIGHT},
    CellType.ABOVE_RIGHT: {Direction.BELOW, Direction.LEFT},
    CellType.ABOVE_LEFT: {Direction.BELOW, Direction.RIGHT},
    None: set(),
}

CELL_TYPE_FROM_ALLOWED_TO_DIRECTIONS: dict[tuple[Direction, Direction], CellType] = {
    (Direction.ABOVE, Direction.BELOW): CellType.VERTICAL,
    (Direction.LEFT, Direction.RIGHT): CellType.HORIZONTAL,
    (Direction.ABOVE, Direction.LEFT): CellType.ABOVE_LEFT,
    (Direction.ABOVE, Direction.RIGHT): CellType.ABOVE_RIGHT,
    (Direction.BELOW, Direction.LEFT): CellType.BELOW_LEFT,
    (Direction.BELOW, Direction.RIGHT): CellType.BELOW_RIGHT,
}


BASE_TIMES: dict[CellType, int] = {
    CellType.OBSTRUCTION: 0,
    CellType.DAMAGE: 0,
    CellType.VERTICAL: 2,
    CellType.HORIZONTAL: 3,
    CellType.BELOW_RIGHT: 5,
    CellType.BELOW_LEFT: 7,
    CellType.ABOVE_RIGHT: 11,
    CellType.ABOVE_LEFT: 13,
}
ROW_FACTOR: int = 1
COLUMN_FACTOR: int = 1000


class Grid:
    def __init__(self, input_string: str):
        self.data: list[str] = input_string.splitlines()

        self.no_of_rows: int = len(self.data)
        self.no_of_columns: int = len(self.data[0])

        self.damages = self._get_damages()

    def _get_damages(self) -> set[tuple[int, int]]:
        damages: set[tuple[int, int]] = set()
        for row, line in enumerate(self.data):
            for column, char in enumerate(line):
                if CellType(char) != CellType.DAMAGE:
                    continue
                damages.add((row, column))
        return damages

    def get_value(self, row: int, column: int) -> CellType | None:
        if row < 0 or column < 0 or row >= self.no_of_rows or column >= self.no_of_columns:
            return None
        char = self.data[row][column]
        return CellType(char)

    def set_value(self, row: int, column: int, cell_type: CellType):
        row_str = self.data[row]
        self.data[row] = row_str[:column] + cell_type.value + row_str[column + 1 :]

    def to_str(self) -> str:
        return "\n".join(row for row in self.data)

    def calculate_time(self) -> int:
        total_time = 0

        for row_index, row in enumerate(self.data):
            for column_index, char in enumerate(row):
                total_time += time_for_position(CellType(char), (row_index, column_index))

        return total_time

    def repair_grid(self, repair_fully: bool = False) -> Grid:
        # TODO: implement 9b, where the trace has to form a continuous circuit

        repaired_damages: set[tuple[int, int]] | None = None
        while repaired_damages is None or len(repaired_damages) > 0:
            repaired_damages = set()
            for row, column in self.damages:
                cell_type = self._repair_damage((row, column))
                if cell_type is None:
                    continue
                self.set_value(row, column, cell_type)
                repaired_damages.add((row, column))
            self.damages -= repaired_damages
        return self

    def _repair_damage(self, damaged_coordinates: tuple[int, int]) -> CellType | None:
        neighbors: dict[Direction, CellType | None] = {
            Direction.ABOVE: self._above(damaged_coordinates),
            Direction.RIGHT: self._right(damaged_coordinates),
            Direction.BELOW: self._below(damaged_coordinates),
            Direction.LEFT: self._left(damaged_coordinates),
        }

        allowed_directions_per_neighbor: dict[Direction, set[Direction]] = {
            direction: ALLOWED_CONNECTIONS_PER_DIRECTION[neighbor] for direction, neighbor in neighbors.items()
        }

        allowed_neighbors_to_connect_to: list[Direction] = [
            direction for direction in Direction if direction in allowed_directions_per_neighbor[direction]
        ]

        if len(allowed_neighbors_to_connect_to) > 2:
            allowed_neighbors_to_connect_to: list[Direction] = [
                direction
                for direction in Direction
                if direction in allowed_directions_per_neighbor[direction]
                if neighbors[direction] != CellType.DAMAGE
            ]

        if len(allowed_neighbors_to_connect_to) != 2:
            return None

        return CELL_TYPE_FROM_ALLOWED_TO_DIRECTIONS.get(
            (allowed_neighbors_to_connect_to[0], allowed_neighbors_to_connect_to[1])
        )

    def _below(self, coordinates: tuple[int, int]) -> CellType | None:
        row, column = coordinates
        return self.get_value(row + 1, column)

    def _above(self, coordinates: tuple[int, int]) -> CellType | None:
        row, column = coordinates
        return self.get_value(row - 1, column)

    def _left(self, coordinates: tuple[int, int]) -> CellType | None:
        row, column = coordinates
        return self.get_value(row, column - 1)

    def _right(self, coordinates: tuple[int, int]) -> CellType | None:
        row, column = coordinates
        return self.get_value(row, column + 1)


def time_for_position(cell_type: CellType, coordinates: tuple[int, int]) -> int:
    row, column = coordinates
    base_time = BASE_TIMES.get(cell_type)
    if base_time is None:
        return 0
    return base_time * (1 + ROW_FACTOR * row + COLUMN_FACTOR * column)


def calculate_time_from_input(input_string: str, repair_fully: bool = False) -> int:
    unrepaired_grid = Grid(input_string)
    repaired_grid = unrepaired_grid.repair_grid(repair_fully)
    return repaired_grid.calculate_time()


medium_test_grid = Grid(medium_test_input).repair_grid()
assert medium_test_grid.to_str() == repaired_medium_test_input

small_test_grid = Grid(small_test_input)
assert small_test_grid.to_str() == small_test_input
assert small_test_grid.calculate_time() == 50104

large_test_grid = Grid(large_test_input).repair_grid()
assert large_test_grid.to_str() == repaired_large_test_input
assert calculate_time_from_input(large_test_input) == 1853455

print("Required time to print mainboard is", calculate_time_from_input(input))

# ------------------------------------------------


medium_test_grid = Grid(medium_test_input).repair_grid(repair_fully=True)
assert medium_test_grid.to_str() == fully_repaired_medium_test_input
assert calculate_time_from_input(medium_test_input, repair_fully=True) == 662985

large_test_grid = Grid(large_test_input).repair_grid(repair_fully=True)
assert large_test_grid.to_str() == fully_repaired_large_test_input
assert calculate_time_from_input(large_test_input, repair_fully=True) == 2663193

print("Required time to fully print the mainboard is", calculate_time_from_input(input, repair_fully=True))
