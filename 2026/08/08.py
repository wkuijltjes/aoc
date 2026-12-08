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
    seed_length = len(params.seed)

    letter_per_position: dict[int, str] = {}
    for position, seed_letter in enumerate(params.seed, start=1):
        letter_per_position[position] = seed_letter

    password: str = ""
    for password_position in range(params.password_start, params.password_start + params.password_length):
        previous_position = password_position
        while previous_position > seed_length:
            previous_position = find_previous_position(previous_position, seed_length)
        password += letter_per_position[previous_position]

    return password


def find_previous_position(position: int, seed_length: int) -> int:
    """
    Given the position (index + 1) for which we want to determine the letter, calculate the position that was used to
    set the given position: in step N the letters on the positions {N + i for i in {0, ..., N-1}} are used to set the
    letters on the positions {x + sum({1, ..., N-1}) + N - i for i in {0, ..., N-1}}. So look up in which step (N) the
    given position was set, to determine from which previous position the letter comes.
    """
    if position <= seed_length:
        return position

    needed_steps = find_needed_steps(position, seed_length)
    i = find_i_from_needed_steps(position, seed_length, needed_steps)
    return needed_steps + i


def find_needed_steps(position: int, seed_length: int) -> int:
    """
    Find the amount of steps N that are needed to reach a constructed string (based on a seed with length `seed_length`)
    that has a length of at least `position`.
    """
    sum = seed_length
    needed_steps = 0
    while sum < position:
        needed_steps += 1
        sum += needed_steps
    return needed_steps


def find_i_from_needed_steps(position: int, seed_length: int, needed_steps: int) -> int:
    """
    For a seed of length x, in step 1 we use the letter on positions {1} = {N+0} to set the letter on positions
    {x+1} = {x+N-0}. The string now has a length of x+1, such that in step 2 we use the letters on position
    {2, 3} = {N+0, N+1} to set the letters on positions {x+3, x+2} = {x+1 + N-0, x+1 + N-1}. The string now has a
    length of x+1+2 = x+3.

    So, after step N-1, the string has a length of x + 1 + 2 + ... + N-1 = x + sum({1, ..., N-1}). Then, in
    step N, we use the letters on positions {N + i for i in {0, ..., N-1}} = {N, ..., N + N-1} = {N, ..., 2*N-1} to set
    the letters on positions {x + sum({1, ..., N-1}) + N, ..., x + sum({1, ..., N-1}) + 1}.

    So, if we can rewrite the position j as x + sum({1, ..., N-1}) + N - i for N > 0 and i in {0, ..., N-1}, then the
    letter on position j is equal to the letter on position N + i. So, given the length of the seed, x, we can determine
    the step number N in which the letter on position j was set using the letter on position N+i.

    j = x + sum({1, ..., N-1}) + N - i
      = x + sum({1, ..., N}) - i
      = x + N*(N + 1)/2 - i
      = x + N²/2 + N/2 - i
    therefore i = x + N²/2 + N/2 - j
    """
    i = seed_length + needed_steps**2 / 2 + needed_steps / 2 - position
    return int(i)


test_password = get_password(test_input)
assert test_password == "dceacbed", f"Test password should be 'dceacbed', found {test_password}"
print("The pass password word is", get_password(input))


# ----------------------------------------

test_password = get_password(test_input, security_protocol=True)
assert test_password == "edebcaac", f"Secure test password should be 'edebcaac', found {test_password}"
print("The extra secure pass password word is", get_password(input, security_protocol=True))
