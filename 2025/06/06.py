from input06 import input

data = [line for line in input.splitlines()]

# Assignment 1


def perform_operation(values: list[int], operation: str) -> int:
    print(values, operation)
    if operation == "*":
        partial_sum = 1
        for value in values:
            partial_sum *= value
        return partial_sum
    else:
        assert operation == "+", "Unexpected operator encountered"
        partial_sum = 0
        for value in values:
            partial_sum += value
        return partial_sum


def calculate_total_sum(data) -> int:
    total_sum: int = 0

    operations = [char for char in data[-1] if char != " "]
    number_of_rows = len(data) - 1
    matrix: list[list[int]] = []
    for j in range(number_of_rows):
        row = data[j].replace("    ", " ").replace("   ", " ").replace("  ", " ")
        matrix.append([int(value) for value in row.split(" ") if value])

    for i, operation in enumerate(operations):
        matrix_values = [matrix[j][i] for j in range(number_of_rows)]
        total_sum += perform_operation(matrix_values, operation)
    return total_sum


print("Total sum:", calculate_total_sum(data))

# Assignment 2


def string_to_digit(string: str) -> int | None:
    value = string.replace(" ", "")
    if value.isdigit():
        return int(value)
    return None


def calculate_total_cephalopod_sum(data: list[str]) -> int:
    total_sum: int = 0

    number_of_columns = max(len(row) for row in data)
    columns: list[int | None] = []
    operations: list[str] = []
    for i in range(number_of_columns):
        column = string_to_digit("".join(row[i] for row in data[:-1]))
        columns.append(column)
        operation = data[-1][i]
        if operation != " ":
            operations.append(operation)

    operation_values: list[int] = []
    operation_index = 0
    for i, column in enumerate(columns):
        if column is not None:
            operation_values.append(column)
        if column is None or i == len(columns) - 1:
            total_sum += perform_operation(operation_values, operations[operation_index])
            operation_index += 1
            operation_values = []
            continue

    return total_sum


print("Total cephalopod sum:", calculate_total_cephalopod_sum(data))
