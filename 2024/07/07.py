# Initialize the input text file from https://adventofcode.com/2024/day/7/input
with open("07.txt", "r") as file:
    calibration_array = [
        [int(x) for x in line.replace(":", "").split()] for line in file
    ]
    test_array = []
    for row in calibration_array:
        test_value = row.pop(0)
        test_array.append(test_value)

# Assignment 1
n = len(test_array)
assert n == len(calibration_array)


def calculate_sum_or_product(
    calibration: list[int], operators: list[int], concatenate: bool
) -> int:
    assert len(operators) + 1 == len(calibration)
    result = calibration[0]
    for i, operator in enumerate(operators):
        if operator == 0:
            result += calibration[i + 1]
        elif operator == 1:
            result = result * calibration[i + 1]
        elif concatenate and operator == 2:
            result = int(str(result) + str(calibration[i + 1]))
    return result


def get_binary(number: int, max: int = 20) -> list[int]:
    binary = []
    decimal = 0
    max_power = max
    powers_of_2 = [
        2 ** (max_power - 1 - j)
        for j in range(max_power)
        if 2 ** (max_power - 1 - j) <= number
    ]
    for power in powers_of_2:
        binary.append(1 if power <= number - decimal else 0)
        decimal = sum(binary[i] * powers_of_2[i] for i in range(len(binary)))
    if binary == []:
        return [0]
    return binary


def sum_correct_calibrations(
    test_array: list[int], calibration_array: list[list[int]], concatenate: bool = False
) -> list[int]:
    correct_calibration_sum = 0
    correct_calibrations = []
    for i, calibration in enumerate(calibration_array):
        if concatenate:
            if (i + 1) % 10 == 0:
                print(f"{i + 1} / {len(test_array)}")
        if calibration == []:
            correct_calibration_sum += test_array[i]
            continue
        m = len(calibration)
        check = test_array[i]

        sum_operators = [0] * (m - 1)
        all_sum = calculate_sum_or_product(calibration, sum_operators, concatenate)
        product_operators = [1] * (m - 1)
        all_product = calculate_sum_or_product(
            calibration, product_operators, concatenate
        )
        concatenate_operators = [2] * (m - 1)
        all_concatenate = calculate_sum_or_product(
            calibration, concatenate_operators, concatenate
        )
        if check in [all_sum, all_product, all_concatenate]:
            correct_calibration_sum += check
            correct_calibrations.append(calibration)
            continue

        for j in range(2 ** (m - 1)):
            test_operators = get_test_operators(j, m - 1)
            if concatenate:
                original_test_operators = [operator for operator in test_operators]
                for k in range(2 ** (m - 1)):
                    test_operators = add_operator_lists(
                        original_test_operators, get_test_operators(k, m - 1)
                    )
                    test_result = calculate_sum_or_product(
                        calibration, test_operators, concatenate
                    )
                    if not check == test_result:
                        continue
                    correct_calibration_sum += check
                    correct_calibrations.append(calibration)
                    break
            if calibration in correct_calibrations:
                break
            if not concatenate:
                test_result = calculate_sum_or_product(
                    calibration, test_operators, concatenate
                )
                if not check == test_result:
                    continue
                correct_calibration_sum += check
                correct_calibrations.append(calibration)
                break
    print(
        "The sum of the correct calibrations is",
        correct_calibration_sum,
        concatenate * "with concatenation included",
    )
    return correct_calibrations


def get_test_operators(j: int, length: int) -> list[int]:
    test_operators = get_binary(j)
    if len(test_operators) != length:
        test_operators = [0] * (length - len(test_operators)) + test_operators
    return test_operators


def add_operator_lists(list_1: list[int], list_2: list[int]) -> list[int]:
    return [list_1[index] + list_2[index] for index in range(len(list_1))]


correct_calibrations = sum_correct_calibrations(
    test_array, calibration_array, concatenate=False
)

# Assignment 2
incorrect_calibrations = [
    calibration if calibration not in correct_calibrations else []
    for calibration in calibration_array
]
sum_correct_calibrations(test_array, incorrect_calibrations, concatenate=True)
