# Initialize the two lists based on the input text file from https://adventofcode.com/2024/day/1/input
with open("01.txt", "r") as file:
    array = [[int(x) for x in line.split()] for line in file]
    data = file.read()

n = len(array)

list_a = [array[i][0] for i in range(n)]
list_b = [array[i][1] for i in range(n)]


# Assignment 1
def find_sorted_distance_between_two_lists(
    list_a: list[int], list_b: list[int]
) -> list[int]:
    assert len(list_a) == len(list_b)
    dist_list = [0] * len(list_a)

    # Copy the two lists
    copy_list_a, copy_list_b = list_a.copy(), list_b.copy()
    for i in range(n):
        # print(min(copy_list_a), min(copy_list_b), abs(min(copy_list_a) - min(copy_list_b)))
        dist_list[i] = abs(min(copy_list_a) - min(copy_list_b))
        copy_list_a.pop(copy_list_a.index(min(copy_list_a)))
        copy_list_b.pop(copy_list_b.index(min(copy_list_b)))

    print("The total distance between the sorted lists is", sum(dist_list))
    return dist_list


dist_list = find_sorted_distance_between_two_lists(list_a, list_b)


# Assignment 2
def times_int_appears_in_list(int: int, list: list[int]) -> int:
    n = len(list)
    int_in_list = [(1 if list[i] == int else 0) for i in range(n)]
    return sum(int_in_list)


def times_list_a_ints_appear_in_list_b(
    list_a: list[int], list_b: list[int]
) -> list[int]:
    return [times_int_appears_in_list(int_a, list_b) for int_a in list_a]


def similarity_score(list_a: list[int], list_b: list[int]) -> int:
    sim_score = 0

    similarity_list = times_list_a_ints_appear_in_list_b(list_a, list_b)
    for i in range(len(list_a)):
        # if similarity_list[i] != 0:
        #     print(list_a[i], "appears", similarity_list[i], "times in list_b")
        sim_score += list_a[i] * similarity_list[i]

    print("The similarity score between the two lists is", sim_score)
    return sim_score


sim_score = similarity_score(list_a, list_b)
