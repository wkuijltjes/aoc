"""
I apologise deeply for the below code but I actually wrote it on an IDE on my phone.
"""

from input01 import input

data = [int(line) for line in input.splitlines()]

id_count: dict[int, int] = {}
for value in data:
    if value not in id_count:
        id_count[value] = 1
    else:
        id_count[value] += 1


def f(x: int) -> int | None:
    return id_count.get(x)


most, second_most, third_most = None, None, None
for id, count in id_count.items():
    if f(most) is None or count >= f(most):
        third_most = second_most
        second_most = most
        most = id
        continue
    if f(second_most) is None or count >= f(second_most):
        third_most = second_most
        second_most = id
        continue
    if f(third_most) is None or count >= f(third_most):
        third_most = id
        continue

for id in [most, second_most, third_most]:
    print(f"{id} ({id_count[id]})")

print(f"Product top 3: {most * second_most * third_most}")

# ------------------------------

least, second_least, third_least = None, None, None
for id, count in id_count.items():
    if f(least) is None or count <= f(least):
        third_least = second_least
        second_least = least
        least = id
        continue
    if f(second_least) is None or count <= f(second_least):
        third_least = second_least
        second_least = id
        continue
    if f(third_least) is None or count <= f(third_least):
        third_least = id

for id in [least, second_least, third_least]:
    print(f"{id} ({id_count[id]})")

print(f"Product bottom 3: {least * second_least * third_least}")
