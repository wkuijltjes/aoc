from input05 import input_ids, input_ranges

ranges = [(int(start), int(end)) for start, end in (line.split("-") for line in input_ranges.splitlines())]
ids = [int(line) for line in input_ids.splitlines()]

# Assignment 1


def count_fresh_ingredients(ranges: list[tuple[int, int]], ids: list[int]) -> int:
    fresh_ingredients = get_fresh_ingredients(ranges, ids)
    return len(fresh_ingredients)


def get_fresh_ingredients(ranges: list[tuple[int, int]], ids: list[int]) -> set[int]:
    fresh_ingredients: set[int] = set()
    for id in ids:
        for fresh_range in ranges:
            if fresh_range[0] <= id <= fresh_range[1]:
                fresh_ingredients.add(id)
                break
    return fresh_ingredients


print("Number of fresh igredients:", count_fresh_ingredients(ranges, ids))

# Assignment 2


def count_possible_fresh_ingredients(ranges: list[tuple[int, int]]) -> int:
    total_range: list[tuple[int, int]] = []
    for fresh_range in sorted(ranges):  # Sort the ranges such that we only have to loop through them once
        candidate_range = fresh_range
        for added_range in total_range:
            if max(fresh_range[0], added_range[0]) <= min(fresh_range[1], added_range[1]):
                new_range = (min(fresh_range[0], added_range[0]), max(fresh_range[1], added_range[1]))
                total_range.remove(added_range)
                candidate_range = new_range
        total_range.append(candidate_range)

    number_of_possibilities = 0
    for possible_range in total_range:
        number_of_possibilities += possible_range[1] - possible_range[0] + 1
    return number_of_possibilities


print("Number of possible fresh igredients:", count_possible_fresh_ingredients(ranges))
