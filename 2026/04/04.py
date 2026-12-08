from collections import defaultdict

from input04 import input
from input04test import input as test_input


def calculate_required_instructions(input: str) -> int:
    number_of_instructions: int = 0

    barcodes: list[str] = input.splitlines()
    for barcode in barcodes:
        number_of_instructions += calculate_fewest_instructions(barcode)

    return number_of_instructions


def calculate_fewest_instructions(barcode: str) -> int:
    stripped_barcode = barcode.strip("?")  # Remove trailing question marks as these may not affect the calculation

    barcode_offsets: dict[str, int] = {}
    barcode_positions: dict[str, list[int]] = defaultdict(list)
    for index, char in enumerate(stripped_barcode):
        if char == "?":
            continue
        offset = barcode_offsets.get(char, None)
        if offset is None:
            barcode_offsets[char] = index
            barcode_positions[char].append(index)
            continue

        barcode_positions[char].append(index)

    if barcode_positions:
        length = len(barcode_positions)  # The minimum length is the amount of unique characters in the stripped barcode
        while length < len(stripped_barcode):
            # breakpoint()
            length_is_wrong = False
            needed_positions: dict[str, int] = {}
            for char, positions in barcode_positions.items():
                needed_positions_for_char = {position % length for position in positions}
                # breakpoint()
                if len(needed_positions_for_char) != 1:
                    length_is_wrong = True
                    break
                needed_positions[char] = needed_positions_for_char.pop()

            if length_is_wrong:
                length += 1
                continue

            possible_positions: dict[str, int] = {char: position % length for char, position in barcode_offsets.items()}
            # breakpoint()
            if len(possible_positions) == len(set(possible_positions.values())):
                break
            length += 1
    else:
        length = 1

    if length == 8:
        print(f"{barcode} ({length})")
    return length


test_cases = [3, 2, 5, 4, 1, 1, 4]
for index, line in enumerate(test_input.splitlines()):
    assert calculate_fewest_instructions(line) == test_cases[index], f"Test case {index} failed: {line}"

print(f"Number of required instructions: {calculate_required_instructions(input)}")


# -------------------------------------
