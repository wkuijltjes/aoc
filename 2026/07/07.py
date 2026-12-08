from dataclasses import dataclass

from input07 import input
from input07test import test_input

SHOVEL = "SHOVEL"
X = "X"

AT = "at "
BETWEEN = "between "
FROM = " from "

counter = 0


@dataclass
class Instruction:
    instruction_text: str

    def location(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        raise NotImplementedError()


class At(Instruction):
    def location(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        referenced_location = self.instruction_text.replace(AT, "")

        global counter
        counter += 1
        return get_coordinates(referenced_location)


class Between(Instruction):
    def __init__(self, instruction_text: str):
        super().__init__(instruction_text)
        _referenced_location_names = self.instruction_text.replace(BETWEEN, "")
        self.referenced_location_names = set(_referenced_location_names.split(" and "))

    def location(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        referenced_locations: list[tuple[int, int]] = []
        for referenced_location_name in self.referenced_location_names:
            if referenced_location_name not in instructions:
                raise ValueError(f"Instruction referenced in Between could not be resolved: {referenced_location_name}")

            referenced_instruction = instructions[referenced_location_name]
            referenced_location = referenced_instruction.location(instructions)
            referenced_locations.append(referenced_location)

        intermediate_location = halfway_point(*referenced_locations)

        global counter
        counter += 1
        return intermediate_location


class DistanceFrom(Instruction):
    def location(self, instructions: dict[str, Instruction]) -> tuple[int, int]:
        delta_coordinates_string, referenced_location_name = self.instruction_text.split(FROM)
        delta_location = get_coordinates(delta_coordinates_string)
        self.referenced_location_names = {referenced_location_name}

        referenced_instruction = instructions[referenced_location_name]
        referenced_location = referenced_instruction.location(instructions)

        projected_location = add_coordinates(delta_location, referenced_location)

        global counter
        counter += 1
        return projected_location


def get_coordinates(coordinates_string: str) -> tuple[int, int]:
    x, y = coordinates_string.split(",")
    return (int(x), int(y))


def add_coordinates(coordinates1: tuple[int, int], coordinates2: tuple[int, int]) -> tuple[int, int]:
    return (coordinates1[0] + coordinates2[0], coordinates1[1] + coordinates2[1])


def halfway_point(coordinates1: tuple[int, int], coordinates2: tuple[int, int]) -> tuple[int, int]:
    horizontal_distance = coordinates2[0] - coordinates1[0]
    vertical_distance = coordinates2[1] - coordinates1[1]
    assert horizontal_distance % 2 == 0 and vertical_distance % 2 == 0, (
        f"Distance between points must be even, Δx={horizontal_distance}, Δy={vertical_distance}"
    )
    return add_coordinates(coordinates1, (horizontal_distance // 2, vertical_distance // 2))


def negate_coordinates(coordinates: tuple[int, int]) -> tuple[int, int]:
    return (-coordinates[0], -coordinates[1])


def create_instructions(input: str) -> dict[str, Instruction]:
    data = input.splitlines()
    instructions: dict[str, Instruction] = {}
    for line in data:
        add_line_to_instructions(instructions, line)
    return instructions


def add_line_to_instructions(instructions: dict[str, Instruction], line: str):
    location_name, bare_instruction = line.split(" is ")
    if bare_instruction.startswith(AT):
        instruction = At(bare_instruction)
    elif bare_instruction.startswith(BETWEEN):
        instruction = Between(bare_instruction)
    elif FROM in bare_instruction:
        instruction = DistanceFrom(bare_instruction)
    else:
        raise ValueError(f"Unknown instruction: {bare_instruction}")
    if location_name in instructions:
        # print(f"Location {location_name} already in instructions, skipping {instruction}")
        return

    instructions[location_name] = instruction


def find_location_of(unknown_location: str, instructions: dict[str, Instruction], report=True) -> tuple[int, int]:
    global counter
    counter = 0

    start_instruction = instructions.get(unknown_location)
    if start_instruction is None:
        raise ValueError(f"Start location could not be determined: {unknown_location}")

    found_location = start_instruction.location(instructions)

    if report:
        print(unknown_location, "found at", found_location, "after", counter, "steps")
    return found_location


test_location = find_location_of(SHOVEL, create_instructions(test_input), report=False)
assert test_location == (10185, 13797), f"{SHOVEL} should be at (10185,13797), but got {test_location}"

full_instructions = create_instructions(input)
find_location_of(SHOVEL, full_instructions)

# ------------------------------------------------------

find_location_of(X, full_instructions)
