from input04 import input

data = [str(line) for line in input.splitlines()]

# Assignment 1


def is_roll(data: list[str], location: complex) -> bool:
    row = int(location.real)
    col = int(location.imag)
    if row >= len(data) or row < 0:
        return False
    if col >= len(data[row]) or col < 0:
        return False
    return data[row][col] == "@"


def count_accessible_rolls(data: list[str]) -> int:
    accessible_rolls = get_accessible_rolls(data)
    return len(accessible_rolls)


def get_accessible_rolls(data: list[str]) -> list[complex]:
    all_rolls: list[complex] = []
    for i in range(len(data)):
        for j in range(len(data[i])):
            if is_roll(data, complex(i, j)):
                all_rolls.append(complex(i, j))

    adjacency_deltas = [
        complex(1, 1),
        complex(1, 0),
        complex(1, -1),
        complex(0, -1),
        complex(-1, -1),
        complex(-1, 0),
        complex(-1, 1),
        complex(0, 1),
    ]
    accessible_rolls: list[complex] = []
    for roll in all_rolls:
        adjacent_rolls: list[complex] = []
        for delta in adjacency_deltas:
            adjacent_location = roll + delta
            if is_roll(data, adjacent_location):
                adjacent_rolls.append(adjacent_location)
        if len(adjacent_rolls) < 4:
            accessible_rolls.append(roll)
    return accessible_rolls


print("Number of rolls that are accessible by a forklift:", count_accessible_rolls(data))

# Assignment 2


def remove_roll(data: list[str], location: complex):
    row = int(location.real)
    col = int(location.imag)
    if row >= len(data) or row < 0:
        return
    if col >= len(data[row]) or col < 0:
        return
    data[row] = data[row][:col] + "." + data[row][col + 1 :]


def count_removable_rolls(data: list[str]) -> int:
    removed_rolls: list[complex] = []
    accessible_rolls = get_accessible_rolls(data)
    while bool(accessible_rolls):
        for accessible_roll in accessible_rolls:
            remove_roll(data, accessible_roll)
            removed_rolls.append(accessible_roll)
        accessible_rolls = get_accessible_rolls(data)
    return len(removed_rolls)


print("Number of rolls that can be iteratively removed:", count_removable_rolls(data))
