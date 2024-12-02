# Initialize the input text file from https://adventofcode.com/2024/day/2/input
with open("02.txt", "r") as file:
    array = [[int(x) for x in line.split()] for line in file]
    data = file.read()


# Assignment 1
def levels_are_close_enough(level1: int, level2: int):
    return 1 <= abs(level1 - level2) <= 3


def report_levels_are_close_enough(report: list[int]) -> bool:
    distance = [abs(report[i] - report[i + 1]) for i in range(len(report) - 1)]
    if max(distance) > 3 or min(distance) < 1:
        return False
    return True


def report_increasing_or_decreasing(report: list[int]) -> bool:
    if all([report[i] < report[i + 1] for i in range(len(report) - 1)]):
        return True
    if all([report[i] > report[i + 1] for i in range(len(report) - 1)]):
        return True
    return False


def is_report_safe(report: list[int]) -> bool:
    if report_increasing_or_decreasing(report) and report_levels_are_close_enough(
        report
    ):
        return True
    return False


def check_number_of_safe_reports(
    array: list[list[int]], problem_dampener_activated: bool = False
) -> int:
    number_of_safe_reports = 0
    safe_reports = []
    for report in array:
        if not is_report_safe(report):
            if not problem_dampener_activated:
                continue
            if not problem_dampener_allows_report(report):
                continue
        # print(report)
        number_of_safe_reports += 1
    print(
        "The number of safe reports is",
        number_of_safe_reports,
        problem_dampener_activated * "with problem dampener activated",
    )
    return safe_reports


safe_reports = check_number_of_safe_reports(array)


# Assignment 2
def problem_dampener_allows_report(report: list[int]) -> bool:
    for i in range(len(report)):
        test_report = report[:i] + report[i + 1 :]
        if is_report_safe(test_report):
            return True
    return False


safe_reports = check_number_of_safe_reports(array, problem_dampener_activated=True)
