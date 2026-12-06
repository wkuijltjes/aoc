from itertools import product

from input05 import input
from input05test import input as test_input

OCTAL = "oct"
BACKSPACE = "bksp"


class ButtonPermutation:
    def __init__(self, buttons: tuple[Button, ...]):
        self.buttons = buttons
        self.name = ";".join(button.button_text for button in buttons)

    def compute_possible_values(self) -> int:
        current_value = 0
        for button in self.buttons:
            current_value = button.next_value(current_value)
        return current_value


class Button:
    def __init__(self, button_text: str):
        self.button_text = button_text

    def next_value(self, current_value: int) -> int:
        raise NotImplementedError()


class AppendButton(Button):
    def __init__(self, button_text: str):
        super().__init__(button_text)
        self.button_value: int = int(self.button_text)

    def next_value(self, current_value: int) -> int:
        return 10 * current_value + self.button_value


class MultiplicationButton(Button):
    def __init__(self, button_text: str):
        super().__init__(button_text)
        self.button_value: int = int(self.button_text.replace("*", ""))

    def next_value(self, current_value: int) -> int:
        return current_value * self.button_value


class DivisionButton(Button):
    def __init__(self, button_text: str):
        super().__init__(button_text)
        self.button_value: int = int(self.button_text.replace("/", ""))

    def next_value(self, current_value: int) -> int:
        return current_value // self.button_value


class ReplaceButton(Button):
    def __init__(self, button_text: str):
        super().__init__(button_text)
        self.old_value_str, self.new_value_str = self.button_text.split("->")

    def next_value(self, current_value: int) -> int:
        current_value_str = str(current_value)
        replaced_value_str = current_value_str.replace(self.old_value_str, self.new_value_str)
        return int(replaced_value_str)


class OctalButton(Button):
    def __init__(self, button_text: str = OCTAL):
        super().__init__(button_text)

    def next_value(self, current_value: int) -> int:
        return int(oct(current_value).replace("0o", ""))


class Backspace(Button):
    def __init__(self, button_text: str = BACKSPACE):
        super().__init__(button_text)

    def next_value(self, current_value: int) -> int:
        return current_value // 10


def compute_total_with_max_buttons(data: str, max_buttons: int) -> int:
    button_strings = data.split(" ")
    buttons = make_buttons(button_strings)
    permutations_per_number_of_steps: dict[int, str] = {}
    for number_of_buttons in range(max_buttons + 1):
        for button_permutation_tuple in product(buttons, repeat=number_of_buttons):
            button_permutation = ButtonPermutation(button_permutation_tuple)
            number_of_steps = button_permutation.compute_possible_values()
            if number_of_steps in permutations_per_number_of_steps:
                continue
            permutations_per_number_of_steps[number_of_steps] = button_permutation.name

    return sum(permutations_per_number_of_steps.keys())


def make_buttons(button_strings: list[str]) -> list[Button]:
    buttons: list[Button] = []
    for button_string in button_strings:
        button_text = button_string.replace("[", "").replace("]", "")
        button = make_button(button_text)
        buttons.append(button)
    return buttons


def make_button(button_text: str) -> Button:
    if button_text.isdigit():
        return AppendButton(button_text)
    if button_text.startswith("*"):
        return MultiplicationButton(button_text)
    if button_text.startswith("/"):
        return DivisionButton(button_text)
    if "->" in button_text:
        return ReplaceButton(button_text)
    if button_text == OCTAL:
        return OctalButton()
    if button_text == BACKSPACE:
        return Backspace()
    else:
        raise ValueError(f"Unknown button type: {button_text}")


test_total_max_3_buttons = compute_total_with_max_buttons(test_input, max_buttons=3)
assert test_total_max_3_buttons == 4268, f"Expected 4268 but got {test_total_max_3_buttons}"

print("The total number with no more than 3 buttons is", compute_total_with_max_buttons(input, max_buttons=3))

# -------------------------------------------


def compute_total_with_max_digits(data: str, number_of_digits: int) -> int:
    upper_bound = 10**number_of_digits
    button_strings = data.split(" ")
    buttons = make_buttons(button_strings)
    values_to_check: set[int] = {0}
    reachable_values: set[int] = set()
    while values_to_check:
        current_value = values_to_check.pop()
        reachable_values.add(current_value)
        for button in buttons:
            transformed_value = button.next_value(current_value)
            if transformed_value >= upper_bound or transformed_value in reachable_values | values_to_check:
                continue
            values_to_check.add(transformed_value)
    return sum(reachable_values)


test_total_max_4_digits = compute_total_with_max_digits(test_input, number_of_digits=4)
assert test_total_max_4_digits == 35332647, f"Expected 35332647 but got {test_total_max_4_digits}"

print("The total number with no more than 4 digits is", compute_total_with_max_digits(input, number_of_digits=4))
