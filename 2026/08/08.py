from dataclasses import dataclass

from input08 import input
from input08test import input as test_input

SEED_KEY = "Seed"
PASSWORD_START_KEY = "Password start"
PASSWORD_LENGTH_KEY = "Password length"

SECURITY_FACTOR = 14
SECURITY_EXTENSION = 10**SECURITY_FACTOR


@dataclass
class Parameters:
    seed: str
    password_start: int
    password_length: int


def read_parameters(data_input: str, security_protocol: bool) -> Parameters:
    data = data_input.splitlines()
    data_dict: dict[str, str] = {}
    for line in data:
        key, value = line.split(":")
        data_dict[key] = value.strip(" ")

    security_extension = SECURITY_EXTENSION if security_protocol else 0

    return Parameters(
        seed=data_dict[SEED_KEY],
        password_start=int(data_dict[PASSWORD_START_KEY]) + security_extension,
        password_length=int(data_dict[PASSWORD_LENGTH_KEY]),
    )


def get_password(data_input: str, security_protocol: bool = False) -> str:
    params = read_parameters(data_input, security_protocol)

    password_start_position = params.password_start
    password_end_position = password_start_position + params.password_length

    letter_per_position: dict[int, str] = {}
    for position, seed_letter in enumerate(params.seed, start=1):
        letter_per_position[position] = seed_letter

    n = 0
    string_length = len(params.seed)
    while string_length <= password_end_position:
        n += 1
        for lookup_position in range(n, 2 * n):
            new_position = string_length + 2 * n - lookup_position
            letter_per_position[new_position] = letter_per_position[lookup_position]

        letter_per_position.pop(n)
        string_length += n

        if security_protocol and n % 10**4 == 0:
            print(f"Step {n}: {f'{string_length:E}'}/{f'{SECURITY_EXTENSION:E}'}")

    password: str = ""
    for password_position in range(password_start_position, password_end_position):
        password += letter_per_position[password_position]

    return password


test_password = get_password(test_input)
check_test_password = "dceacbed"
assert test_password == check_test_password, f"Test password should be {check_test_password}, found {test_password}"
real_password = get_password(input)
check_real_password = "hnnrsmtrnbhrpsmh"
assert real_password == check_real_password, f"Real password should be {check_real_password}, found {real_password}"
print("The pass password word is", real_password)


# ----------------------------------------

test_password = get_password(test_input, security_protocol=True)
check_test_password = "edebcaac"
assert test_password == check_test_password, (
    f"Secure test password should be {check_test_password}, found {test_password}"
)
print("The extra secure pass password word is", get_password(input, security_protocol=True))
