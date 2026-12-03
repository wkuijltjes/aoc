from itertools import combinations

from input03 import input
from input03test import input1_1, input1_2, input1_3, input1_4, input2_1, input2_2, input2_3, input2_4, input5, input30
from input03test_rotated import (
    rot_input1_1,
    rot_input1_2,
    rot_input1_3,
    rot_input1_4,
    rot_input5,
    rot_input6_1,
    rot_input6_2,
    rot_input196,
)


def is_tree(char: str) -> bool:
    return char == "#"


def calculate_upright_squares(input: str) -> int:
    number_of_squares: int = 0

    lines = input.splitlines()

    m = len(lines)
    n = len(lines[0])

    tree_locations: list[tuple[int, int]] = []
    for i in range(m):
        line = lines[i]
        for j in range(n):
            char = line[j]
            if is_tree(char):
                tree_locations.append((i, j))

    for tree, next_tree in combinations(tree_locations, 2):
        # The first other tree has to be in the same row, otherwise it is not a possible candidate
        if tree[0] != next_tree[0]:
            continue

        distance = next_tree[1] - tree[1]
        if distance <= 0:
            continue
        if tree[0] + distance >= m or tree[1] + distance >= n:
            continue

        other_needed_trees = [
            (tree[0] + distance, tree[1]),
            (tree[0] + distance, tree[1] + distance),
        ]
        if all(other_needed_tree in tree_locations for other_needed_tree in other_needed_trees):
            number_of_squares += 1
            # print(distance, [tree, next_tree, *other_needed_trees])
    return number_of_squares


for test_input, no_of_squares in [
    (input1_1, 1),
    (input1_2, 1),
    (input1_3, 1),
    (input1_4, 1),
    (input2_1, 2),
    (input2_2, 2),
    (input2_3, 2),
    (input2_4, 2),
    (input5, 5),
    (input30, 30),
]:
    assert calculate_upright_squares(test_input) == no_of_squares
print(f"Number of squares: {calculate_upright_squares(input)}")


# -------------------------------------
def calculate_all_squares(input: str) -> int:
    found_squares: set[tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]] = set()

    lines = input.splitlines()

    m = len(lines)
    n = len(lines[0])

    tree_locations: list[tuple[int, int]] = []
    for i in range(m):
        line = lines[i]
        for j in range(n):
            char = line[j]
            if is_tree(char):
                tree_locations.append((i, j))

    for tree, next_tree in combinations(tree_locations, 2):
        # if any(tree in square for square in found_squares):
        #     continue
        distance_vector = (next_tree[0] - tree[0], next_tree[1] - tree[1])
        if distance_vector[0] < 0 or distance_vector[1] < 0:
            continue

        perpendicular_distance_vector = (distance_vector[1], -distance_vector[0])

        other_needed_trees = [
            (
                tree[0] + perpendicular_distance_vector[0] + distance_vector[0],
                tree[1] + perpendicular_distance_vector[1] + distance_vector[1],
            ),
            (tree[0] + perpendicular_distance_vector[0], tree[1] + perpendicular_distance_vector[1]),
        ]
        if all(other_needed_tree in tree_locations for other_needed_tree in other_needed_trees):
            square = (tree, next_tree, other_needed_trees[0], other_needed_trees[1])
            if any(all(tree in other_square for tree in square) for other_square in found_squares):
                continue
            found_squares.add(square)
            # print(distance_vector, square)
    return len(found_squares)


for test_input, no_of_squares in [
    (rot_input1_1, 1),
    (rot_input1_2, 1),
    (rot_input1_3, 1),
    (rot_input1_4, 1),
    (rot_input6_1, 6),
    (rot_input6_2, 6),
    (rot_input5, 5),
    (rot_input196, 196),
]:
    assert calculate_all_squares(test_input) == no_of_squares
print(f"Number of squares: {calculate_all_squares(input)}")
