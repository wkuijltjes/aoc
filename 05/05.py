# Initialize the input text file from https://adventofcode.com/2024/day/5/input
with open("05a.txt", "r") as file:
    order_array = [[int(x) for x in line.replace("|", " ").split()] for line in file]
    order_data = file.read()
with open("05b.txt", "r") as file:
    update_array = [[int(x) for x in line.replace(",", " ").split()] for line in file]
    update_data = file.read()


# Assignment 1
def get_correct_updates(
    update_array: list[list[int]], order_array: list[list[int]]
) -> list[list[int]]:
    correct_updates = []
    for update in update_array:
        check_update = []
        for page in update:
            orders_with_page = [order for order in order_array if page in order]
            for order in orders_with_page:
                order_index = order.index(page)
                other_page = order[0] if order_index == 1 else order[1]
                if other_page not in update:
                    continue
                page_update_index = update.index(page)
                other_page_update_index = update.index(other_page)
                if (
                    order_index == 0 and page_update_index > other_page_update_index
                ) or (order_index == 1 and page_update_index < other_page_update_index):
                    check_update.append(False)
                    break
                check_update.append(True)
        if all(check_update):
            correct_updates.append(update)
    return correct_updates


def middle_page_sum(updates: list[list[int]], correct: bool) -> int:
    middle_page_sum = 0
    for update in updates:
        n = len(update)
        if n == 0:
            continue
        assert (n + 1) % 2 == 0
        middle_page_sum += update[int((n - 1) / 2)]
    print(
        "The sum of the middle pages of the "
        + "ordered in" * (not correct)
        + "correct updates is",
        middle_page_sum,
    )
    return middle_page_sum


correct_updates = get_correct_updates(update_array, order_array)
correct_result = middle_page_sum(correct_updates, correct=True)


# Assignment 2
def get_ordered_updates(
    update_array: list[list[int]], order_array: list[list[int]]
) -> list[list[int]]:
    order_dict = get_order_dict(order_array)

    ordered_updates = []
    for update in update_array:
        ordered_updates.append(order_update(update, order_dict))
    return ordered_updates


def get_order_dict(order_array: list[list[int]]) -> list[list[int]]:
    order_dict = {}
    for order in order_array:
        if order[0] not in order_dict.keys():
            order_dict.update({order[0]: [order[1]]})
            continue
        order_dict[order[0]].append(order[1])
    return order_dict


def order_update(update: list[int], order_dict: dict[int, list[int]]) -> list[int]:
    n = len(update)
    ordered_update = [0 for i in range(n)]
    for page in update:
        # print(page, order_dict[page])
        page_swaps = []
        for check_page in update:
            if check_page not in order_dict[page]:
                continue
            page_swaps.append(check_page)
        ordered_update[n - (len(page_swaps) + 1)] = page
        # print(page, len(page_swaps), page_swaps)
    # print(update, "ordered into", ordered_update)
    return ordered_update


unordered_incorrect_updates = [
    update for update in update_array if update not in correct_updates
]
incorrect_updates = get_ordered_updates(unordered_incorrect_updates, order_array)
incorrect_result = middle_page_sum(incorrect_updates, correct=False)
