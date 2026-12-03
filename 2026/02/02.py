from enum import IntEnum

from input02 import input


class Pattern(IntEnum):
    r = 0
    o = 1
    y = 2
    g = 3
    b = 4
    v = 5


def pattern_from_str(color: str) -> Pattern:
    if color == "r":
        return Pattern.r
    if color == "o":
        return Pattern.o
    if color == "y":
        return Pattern.y
    if color == "g":
        return Pattern.g
    if color == "b":
        return Pattern.b
    if color == "v":
        return Pattern.v


def distance(current_color: Pattern, next_color: Pattern) -> int:
    difference = (next_color - current_color) % 6
    if difference == 0:
        return 6
    return difference


location: dict[int, str] = {}
for i in range(10):
    location[i] = Pattern(i % 6)

program = input


def total_distance(program: str) -> int:
    current_index = 0
    for next_color_str in program:
        current_color = Pattern(current_index % 6)
        next_color = pattern_from_str(next_color_str)
        distance_value = distance(current_color, next_color)
        # print(
        #     f"Current color: {current_color.name}={current_color.value} ({current_index}), next color: {next_color.name}={next_color.value}, distance: {distance_value}"
        # )
        current_index += distance_value
    return current_index


assert total_distance("obbvb") == 16
assert total_distance("roygbv") == 11
assert total_distance("vbgyor") == 30
assert total_distance("vvvvvv") == 35
print(f"Total distance: {total_distance(program)}")

# -----------------------------------


def maximum_distance(program: str) -> tuple[str, int]:
    current_index = 0
    used_program = ""
    remaining_program = program
    while remaining_program:
        current_color = Pattern(current_index % 6)

        next_color = color_with_maximum_distance(remaining_program, current_color)
        used_program += next_color.name
        next_color_index = remaining_program.index(next_color.name)
        remaining_program = remaining_program[:next_color_index] + remaining_program[next_color_index + 1 :]

        distance_value = distance(current_color, next_color)
        # print(
        #     f"Current color: {current_color.name}={current_color.value} ({current_index}), next color: {next_color.name}={next_color.value}, distance: {distance_value}"
        # )
        current_index += distance_value
    return used_program, current_index


def color_with_maximum_distance(remaining_program: str, current_color: Pattern) -> Pattern:
    remaining_colors = {pattern_from_str(color) for color in remaining_program}
    sorted_colors = sorted(remaining_colors, key=lambda color: distance(current_color, color), reverse=True)
    return sorted_colors[0]


assert maximum_distance("rybryb") == ("rrbbyy", 32)
assert maximum_distance("vrvbvg") == ("rvvvbg", 33)
assert maximum_distance("groovyyoyo")[1] == 55
assert maximum_distance("roygbvroygbvroygbv")[1] == 103
print(f"Maximum distance: {maximum_distance(program)[1]}")
