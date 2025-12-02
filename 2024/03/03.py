# Initialize the input text file from https://adventofcode.com/2024/day/3/input
with open("03.txt", "r") as file:
    data = file.read()


# Assignment 1
def format_data(data):
    enters_and_whitespaces = data.replace("\n", "").replace(" ", "")
    enablers_and_disablers = enters_and_whitespaces.replace("do()", "\n1\n").replace(
        "don't()", "\n0\n"
    )
    multiplications = (
        enablers_and_disablers.replace("mul(", "\n")
        .replace(",", " ")
        .replace(")", "\n")
    )
    return multiplications


def filter_out_nonnumeric_data(data):
    for symbol in data:
        if not (symbol.isnumeric() or symbol in {"\n", " "}):
            data = data.replace(symbol, ".1 ")
    return data


def preprocess_data() -> list[list[int]]:
    with open("03_filtered.txt", "w") as file:
        formatted_data = format_data(data)
        filtered_data = filter_out_nonnumeric_data(formatted_data)
        file.write(filtered_data)

    with open("03_filtered.txt", "r") as file:
        lines_file = file.readlines()

    with open("03_filtered.txt", "w") as file:
        file.write("1\n")
        for line in lines_file:
            if line[0] not in {".", "\n", " "} and ".1" not in line:
                file.write(line)

    with open("03_filtered.txt", "r") as file:
        preprocessed_file = [line for line in file if line[0] != "."]
        return [[int(x) for x in line.split()] for line in preprocessed_file]


def select_pairs(
    list_of_possible_pairs: list[float], enabler_activated: bool = False
) -> list[list[int]]:
    pairs = []
    for pair in list_of_possible_pairs:
        if len(pair) == 1 and pair[0] in {0, 1}:
            enabled = pair[0] == 1
        elif len(pair) == 2:
            if enabler_activated and not enabled:
                continue
            pairs.append(pair)
        continue
    return pairs


def dot_product(pairs: list[list[int]]) -> int:
    dot_product = 0
    for pair in pairs:
        dot_product += pair[0] * pair[1]
    return dot_product


def determine_multiplication_sum(
    array: list[list[int]], enabler_activated: bool = False
) -> int:
    pairs = select_pairs(array, enabler_activated)
    result = dot_product(pairs)
    print(
        "The sum of valid mul(X,Y) pairs is",
        result,
        enabler_activated * "with enabler/disabler activated",
    )
    return result


array = preprocess_data()

result = determine_multiplication_sum(array)


# Assignment 2
result_with_enabler = determine_multiplication_sum(array, enabler_activated=True)
