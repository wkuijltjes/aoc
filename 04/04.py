# Initialize the input text file from https://adventofcode.com/2024/day/4/input
with open("04.txt", "r") as file:
    array = [[x for x in line.split()] for line in file]
    data = file.read()


# Assignment 1
def delta(coords1: tuple[int, int], coords2: tuple[int, int], n) -> int:
    for coord in [coord1 for coord1 in coords1] + [coord2 for coord2 in coords2]:
        assert 0 <= coord < n
    return (coords1[0] - coords2[0], coords1[1] - coords2[1])


def get_diagonal_neighbors(coords: tuple[int, int], n) -> list[tuple[int, int]]:
    neighbors = []
    if coords[0] != 0:
        if coords[1] != 0:
            neighbors.append((coords[0] - 1, coords[1] - 1))
        if coords[1] != n - 1:
            neighbors.append((coords[0] - 1, coords[1] + 1))
    if coords[0] != n - 1:
        if coords[1] != 0:
            neighbors.append((coords[0] + 1, coords[1] - 1))
        if coords[1] != n - 1:
            neighbors.append((coords[0] + 1, coords[1] + 1))
    return neighbors


def get_all_neighbors(coords: tuple[int, int], n) -> list[tuple[int, int]]:
    neighbors = []
    if coords[0] != 0:
        neighbors.append((coords[0] - 1, coords[1]))
    if coords[0] != n - 1:
        neighbors.append((coords[0] + 1, coords[1]))
    if coords[1] != 0:
        neighbors.append((coords[0], coords[1] - 1))
    if coords[1] != n - 1:
        neighbors.append((coords[0], coords[1] + 1))
    return neighbors + get_diagonal_neighbors(coords, n)


def find_XMAS_letters(array: list[list[str]]) -> list[list[tuple[int, int]]]:
    list_of_X, list_of_M, list_of_A, list_of_S = [], [], [], []
    for i in range(len(array)):
        for j in range(len(array[i][0])):
            if array[i][0][j] == "X":
                list_of_X.append((i, j))
            elif array[i][0][j] == "M":
                list_of_M.append((i, j))
            elif array[i][0][j] == "A":
                list_of_A.append((i, j))
            elif array[i][0][j] == "S":
                list_of_S.append((i, j))
    return [list_of_X, list_of_M, list_of_A, list_of_S]


def find_XMAS_times(XMAS_letters: list[list[tuple[int, int]]], n: int) -> int:
    [list_of_X, list_of_M, list_of_A, list_of_S] = XMAS_letters

    XMAS_times = 0
    for coords_X in list_of_X:
        neighbors_of_X = get_all_neighbors(coords_X, n)
        for coords_M in neighbors_of_X:
            if coords_M not in list_of_M:
                continue
            delta_XM = delta(coords_X, coords_M, n)
            neighbors_of_M = get_all_neighbors(coords_M, n)
            for coords_A in neighbors_of_M:
                if coords_A not in list_of_A:
                    continue
                delta_MA = delta(coords_M, coords_A, n)
                if delta_XM != delta_MA:
                    continue
                neighbors_of_A = get_all_neighbors(coords_A, n)
                for coords_S in neighbors_of_A:
                    if coords_S not in list_of_S:
                        continue
                    delta_AS = delta(coords_A, coords_S, n)
                    if delta_MA != delta_AS:
                        continue
                    XMAS_times += 1
    print("The amount of XMAS is", XMAS_times)


XMAS_letters = find_XMAS_letters(array)

m = len(array)
n = len(array[0][0])
assert m == n

find_XMAS_times(XMAS_letters, n)


# Assignment 2
def find_X_MAS_times(XMAS_letters: list[list[tuple[int, int]]], n: int) -> int:
    [_, list_of_M, list_of_A, list_of_S] = XMAS_letters

    X_MAS_times = 0
    for coords_A in list_of_A:
        MAS_times = 0
        neighbors_of_A = get_diagonal_neighbors(coords_A, n)
        for coords_M in neighbors_of_A:
            if coords_M not in list_of_M:
                continue
            delta_MA = delta(coords_M, coords_A, n)
            coords_S = (coords_A[0] - delta_MA[0], coords_A[1] - delta_MA[1])
            if coords_S not in list_of_S:
                continue
            MAS_times += 1
            if MAS_times != 2:
                continue
            X_MAS_times += 1
    print("The amount of X-MAS is", X_MAS_times)


find_X_MAS_times(XMAS_letters, n)
