from input07 import input

data = [line for line in input.splitlines()]

# Assignment 1


def is_a_split(data: list[str], location: complex) -> bool:
    row = int(location.imag)
    col = int(location.real)
    if row >= len(data) or row < 0:
        return False
    if col >= len(data[row]) or col < 0:
        return False
    return data[row][col] == "^"


def is_beam_origin(char: str) -> bool:
    return char == "S"


def down(location: complex) -> complex:
    return complex(location.real, location.imag + 1)


def left(location: complex) -> complex:
    return complex(location.real - 1, location.imag)


def right(location: complex) -> complex:
    return complex(location.real + 1, location.imag)


def update_and_draw_data(data: list[str], beam_locations: set[complex]):
    for beam_location in beam_locations:
        i = int(beam_location.real)
        j = int(beam_location.imag)
        data[j] = data[j][:i] + "|" + data[j][i + 1 :]

    for line in data:
        print(line)


def calculate_beam_splits(data: list[str]) -> int:
    hit_beam_splits: set[complex] = set()

    beam_locations: set[complex] = set()
    new_beam_locations: set[complex] = set()
    splitter_positions: set[complex] = set()
    for j in range(len(data)):
        for i, char in enumerate(data[j]):
            location = complex(i, j)
            if is_beam_origin(char):
                new_beam_locations.add(down(location))
            if is_a_split(data, location):
                splitter_positions.add(location)

    while bool(new_beam_locations):
        location = new_beam_locations.pop()
        beam_locations.add(location)

        candidate_location = down(location)
        if candidate_location.imag >= len(data):
            continue
        if is_a_split(data, candidate_location):
            new_beam_locations |= {left(candidate_location), right(candidate_location)}
            hit_beam_splits.add(candidate_location)
        else:
            new_beam_locations.add(candidate_location)

    update_and_draw_data(data, beam_locations)
    return len(hit_beam_splits)


print("Times the tachyon beam is split (classical):", calculate_beam_splits(data))


# Assignment 2


def calculate_timelines(data: list[str], number_of_timelines: int = 0, location: complex | None = None) -> int:
    # print(location, number_of_timelines)
    if location is None:
        for i, char in enumerate(data[0]):
            if not is_beam_origin(char):
                continue
            number_of_timelines = calculate_timelines(data, number_of_timelines, location=down(complex(i, 0)))
            break
    else:
        if location.imag >= len(data):
            number_of_timelines += 1
            return number_of_timelines
        if is_a_split(data, location):
            number_of_timelines = calculate_timelines(data, number_of_timelines, location=left(location))
            number_of_timelines = calculate_timelines(data, number_of_timelines, location=right(location))
        else:
            number_of_timelines = calculate_timelines(data, number_of_timelines, location=down(location))
    return number_of_timelines


print("Number of possible timelines (quantum):", calculate_timelines(data))
