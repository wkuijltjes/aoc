# Initialize the two lists based on the input text file from https://adventofcode.com/2025/day/2/input
with open("02.txt", "r") as file:
    array = [line.split(",") for line in file]
    data = file.read()

id_ranges = [id_range.split("-") for id_range in array[0]]

# Assignment 1
invalid_ids: list[int] = []

for id_range in id_ranges:
    begin_id, end_id = int(id_range[0]), int(id_range[1])
    for id in range(begin_id, end_id + 1):
        id_str = str(id)

        id_length = len(id_str)
        substrings = {
            id_str[i:j]
            for i in range(id_length)
            for j in range(i + 1, id_length // 2 + 1)
            if str(int(id_str[i:j])) == id_str[i:j] and id_str[i:j] != "0"
        }

        for substring in substrings:
            if 2 * substring != id_str:
                continue
            invalid_ids.append(id)
            # print(id_str, "is invalid")
            break

print("Sum of invalid IDs (once-repeating substring):", sum(invalid_ids))


# Assignment 2
invalid_ids: list[int] = []

for id_range in id_ranges:
    begin_id, end_id = int(id_range[0]), int(id_range[1])
    for id in range(begin_id, end_id + 1):
        id_str = str(id)

        id_length = len(id_str)
        substrings = {
            id_str[i:j]
            for i in range(id_length)
            for j in range(i + 1, id_length // 2 + 1)
            if str(int(id_str[i:j])) == id_str[i:j] and id_str[i:j] != "0"
        }
        # print("Checking ID", id_str, "with substrings:", substrings)

        for substring in substrings:
            substring_length = len(substring)
            max_multiple = id_length // substring_length
            if all(
                (multiple * substring) != id_str
                for multiple in range(2, max_multiple + 1)
            ):
                continue
            invalid_ids.append(id)
            # print(id_str, "is invalid")
            break

print("Sum of invalid IDs (multiple-repeating substring):", sum(invalid_ids))
