# Initialize the two lists based on the input text file from https://adventofcode.com/2025/day/1/input
with open("01.txt", "r") as file:
    array = [line.replace("\n", "") for line in file]
    data = file.read()

n = len(array)

# Assignment 1
dial_ends_at_0: int = 0
dial_goes_through_0: int = 0

current_no: int = 50
for row in array:
    direction = 1 if row[0] == "R" else -1
    distance = int(row[1:])
    delta = direction * distance

    current_no = (current_no + delta) % 100
    if current_no == 0:
        dial_ends_at_0 += 1

print("The number of times the dial ends at 0:", dial_ends_at_0)


# Assignment 2
dial_goes_through_0: int = 0

current_no: int = 50
for row in array:
    direction = 1 if row[0] == "R" else -1
    distance = int(row[1:])
    delta = direction * distance

    for i in range(distance):
        if (current_no + direction) % 100 == 0:
            dial_goes_through_0 += 1
        current_no = (current_no + direction) % 100

print("The number of times the dial points at 0:", dial_goes_through_0)
