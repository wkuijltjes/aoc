# Initialize the two lists based on the input text file from https://adventofcode.com/2025/day/3/input
with open("03.txt", "r") as file:
    array = [line.replace("\n", "") for line in file]
    data = file.read()


joltages_per_bank = [[int(i) for i in data] for data in array]


def combined_joltage(test_joltage: list[int]) -> int:
    n = len(test_joltage) - 1
    sum = 0
    for i, joltage in enumerate(test_joltage):
        sum += 10 ** (n - i) * joltage
    return sum


# Assignment 1
total_joltage = 0
for joltages in joltages_per_bank:
    max_joltage = max(joltages)
    max_joltage_index = joltages.index(max_joltage)

    if max_joltage_index != len(joltages) - 1:
        second_highest_joltage = max(joltages[max_joltage_index + 1 :])
        selected_joltages = [max_joltage, second_highest_joltage]
    else:
        second_highest_joltage = max(joltages[:max_joltage_index])
        selected_joltages = [second_highest_joltage, max_joltage]

    bank_joltage = combined_joltage(selected_joltages)
    total_joltage += bank_joltage

    # print(joltages)
    # print(bank_joltage)

print("Total output joltage with 2 batteries:", total_joltage)


# Assignment 2
total_joltage = 0
for joltages in joltages_per_bank:
    selected_joltages: list[int] = []

    # print(joltages)
    no_of_batteries = 12

    removed_numbers = 0
    while len(joltages) > 12:
        remove_index = len(joltages) - 1
        for i, joltage in enumerate(joltages):
            compare_bank_joltage = combined_joltage(
                joltages[:remove_index] + joltages[remove_index + 1 :]
            )
            i_bank_joltage = combined_joltage(joltages[:i] + joltages[i + 1 :])
            if compare_bank_joltage < i_bank_joltage:
                remove_index = i

        joltages.pop(remove_index)
        removed_numbers += 1

    bank_joltage = combined_joltage(joltages)
    total_joltage += bank_joltage

    # print(bank_joltage)

print("Total output joltage with 12 batteries:", total_joltage)
