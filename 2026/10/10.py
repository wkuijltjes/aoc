from input10 import input
from input10test import test_input

DISTANCE_1_MOVEMENTS: set[complex] = {1, -1, 1j, -1j}


def calculate_steps_product(input_data: str):
    input_blocks = input_data.split("\n\n")

    steps_product = 1
    for input_block in input_blocks:
        block_lines = input_block.splitlines()
        steps_product *= calculate_steps(block_lines)
    return steps_product


def is_valid_path(block_lines: list[str], position: complex) -> bool:
    row = int(position.real)
    column = int(position.imag)
    char = block_lines[row][column]
    return char in {".", "@"}


def calculate_steps(block_lines: list[str]) -> int:
    robot_positions: set[complex] = set()
    shelter_positions: set[complex] = set()

    for row, line in enumerate(block_lines):
        for column, char in enumerate(line):
            if char == "S":
                robot_positions.add(complex(row, column))
            elif char == "@":
                shelter_positions.add(complex(row, column))

    number_of_steps = 0
    for robot_position in robot_positions:
        number_of_steps += find_shelter(robot_position, shelter_positions, block_lines)
    return number_of_steps


def find_shelter(robot_position: complex, shelter_positions: set[complex], block_lines: list[str]) -> int:
    number_of_steps = 1
    neighbor_positions: set[complex] = {
        robot_position + move for move in DISTANCE_1_MOVEMENTS if is_valid_path(block_lines, robot_position + move)
    }
    seen_positions: set[complex] = {robot_position}

    while not any(neighbor_position in shelter_positions for neighbor_position in neighbor_positions):
        number_of_steps += 1
        seen_positions |= neighbor_positions
        neighbor_positions = {
            new_position
            for neighbor_position in neighbor_positions
            for move in DISTANCE_1_MOVEMENTS
            if (new_position := neighbor_position + move) not in seen_positions
            and is_valid_path(block_lines, new_position)
        }
    return number_of_steps


def is_located_next_to_a_shelter(position: complex, shelter_positions: set[complex]) -> bool:
    distance_1_movements = {1, -1, 1j, -1j}
    return any(position + move in shelter_positions for move in distance_1_movements)


assert calculate_steps_product(test_input) == 48384
print("The product of the number of robot steps is", calculate_steps_product(input))
