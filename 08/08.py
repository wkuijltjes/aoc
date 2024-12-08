# Initialize the input text file from https://adventofcode.com/2024/day/6/input
with open("08.txt", "r") as file:
    antenna_map = [[str(x) for x in line.replace("\n", "")] for line in file]

# Assignment 1


def find_frequency_positions(
    antenna_map: list[list[str]],
) -> list[list[tuple[int, int]]]:
    list_of_frequencies = []
    list_of_antennas = []

    for i in range(len(antenna_map)):
        for j in range(len(antenna_map[i])):
            if antenna_map[i][j] == ".":
                continue
            if antenna_map[i][j] not in list_of_frequencies:
                list_of_frequencies.append(antenna_map[i][j])
                list_of_antennas.append([(i, j)])
            else:
                list_of_antennas[list_of_frequencies.index(antenna_map[i][j])].append(
                    (i, j)
                )
    return list_of_antennas


def find_antinode_positions(
    antenna_positions: list[list[tuple[int, int]]],
    n: int,
    higher_harmonics: bool = False,
) -> list[list[tuple[int, int]]]:
    list_of_antinodes = []
    for frequency_antennas in antenna_positions:
        if len(frequency_antennas) < 2:
            continue
        for i, antenna in enumerate(frequency_antennas):
            for other_antenna in frequency_antennas[i + 1 :]:
                list_of_antinodes = add_valid_antinodes(
                    antenna, other_antenna, n, list_of_antinodes, higher_harmonics
                )
    unique_antinodes = []
    for antinode in list_of_antinodes:
        if antinode not in unique_antinodes:
            unique_antinodes.append(antinode)
    print(
        "The number of unique antinodes within the grid is",
        len(unique_antinodes),
        higher_harmonics * "including higher harmonics",
    )
    return unique_antinodes


def add_valid_antinodes(
    coord1: tuple[int, int],
    coord2: tuple[int, int],
    n: int,
    list_of_antinodes: list[list[tuple[int, int]]],
    higher_harmonics: bool,
) -> list[tuple[int, int]]:
    delta_vector = delta(coord1, coord2)
    if not higher_harmonics:
        antinode_1 = (coord1[0] - delta_vector[0], coord1[1] - delta_vector[1])
        antinode_2 = (coord2[0] + delta_vector[0], coord2[1] + delta_vector[1])
        possible_antinodes = [antinode_1, antinode_2]
    else:
        possible_antinodes = []
        for i in range(n):
            antinode_1 = (
                coord1[0] - i * delta_vector[0],
                coord1[1] - i * delta_vector[1],
            )
            possible_antinodes.append(antinode_1)
            antinode_2 = (
                coord2[0] + i * delta_vector[0],
                coord2[1] + i * delta_vector[1],
            )
            possible_antinodes.append(antinode_2)
    valid_antinodes = [
        antinode for antinode in possible_antinodes if is_in_bounds(antinode, n)
    ]
    for antinode in valid_antinodes:
        list_of_antinodes.append(antinode)
    return list_of_antinodes


def delta(coords1: tuple[int, int], coords2: tuple[int, int]) -> int:
    return (coords2[0] - coords1[0], coords2[1] - coords1[1])


def is_in_bounds(coords: tuple[int, int], n: int) -> bool:
    return 0 <= coords[0] < n and 0 <= coords[1] < n


antenna_positions = find_frequency_positions(antenna_map)
find_antinode_positions(antenna_positions, len(antenna_map), higher_harmonics=False)

# Assignment 2
find_antinode_positions(antenna_positions, len(antenna_map), higher_harmonics=True)
