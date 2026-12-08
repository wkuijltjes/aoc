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

    required_input_length = params.password_start + params.password_length
    password_start_index = params.password_start - 1
    password_end_index = password_start_index + params.password_length

    step_no = 1
    algorithm_input = params.seed
    while len(algorithm_input) < required_input_length:
        algorithm_input = algorithm(algorithm_input, step_no, security_protocol)
        step_no += 1

    return algorithm_input[password_start_index:password_end_index]


def algorithm(algorithm_input: str, step_no: int, security_protocol: bool) -> str:
    index = step_no - 1
    reversed_new_letters = algorithm_input[index : index + step_no]
    new_letters = reversed_new_letters[::-1]
    algorithm_input = algorithm_input + new_letters
    if security_protocol:
        secure_factor = int(SECURITY_EXTENSION / 10 ** (SECURITY_FACTOR - 3))
        if step_no % secure_factor == 0:
            print(f"{step_no}/{SECURITY_EXTENSION}")
    return algorithm_input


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
