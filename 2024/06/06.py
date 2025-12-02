# Initialize the input text file from https://adventofcode.com/2024/day/6/input
with open("06.txt", "r") as file:
    map = [[str(x) for x in line.replace("\n", "")] for line in file]


# Assignment 1
def find_map_size(input_map: list[list[str]]) -> int:
    assert len(input_map) == len(input_map[0])
    return len(input_map)


def find_start_point(input_map: list[list[str]]) -> tuple[int, int]:
    n = find_map_size(input_map)
    for i in range(n):
        for j in range(n):
            if input_map[i][j] == "^":
                start_point = (i, j)
                return start_point


def make_step(
    input_map: list[list[str]], position: tuple[int, int], direction: tuple[int, int]
) -> tuple[tuple[int, int], tuple[int, int]]:
    new_position = (position[0] + direction[0], position[1] + direction[1])
    new_direction = direction
    if is_out_of_bounds(new_position, find_map_size(input_map)):
        return new_position, new_direction
    if input_map[new_position[0]][new_position[1]] in ["#", "O"]:
        new_direction = (direction[1], -direction[0])
        new_position = (position[0] + new_direction[0], position[1] + new_direction[1])
    return new_position, new_direction


def walk(input_map: list[list[str]], start_point: tuple[int, int]) -> list[list[str]]:
    position = start_point
    direction = (-1, 0)
    path = []
    n = find_map_size(input_map)
    # print(position, direction)
    while not is_out_of_bounds(position, n):
        position, direction = make_step(input_map, position, direction)
        path.append(position)
        # print(position, direction)
        if detect_loop(path):
            return path
    return path


def is_out_of_bounds(position: tuple[int, int], n: int) -> bool:
    boundaries = {-1, n}
    if position[0] in boundaries or position[1] in boundaries:
        return True
    return False


def detect_loop(path: list[tuple[int, int]]) -> bool:
    last_position = path[-1]
    if last_position not in path[:-1]:
        return False
    previous_index = path[:-1].index(last_position)
    if path[previous_index - 1] == path[-2]:
        return True
    return False


def draw_path_on_map(
    file_name: str,
    input_map: list[list[str]],
    path: list[tuple[int, int]],
    draw_loop: bool = False,
) -> list[list[str]]:
    n = find_map_size(input_map)
    drawn_map = [[row[j] for j in range(n)] for row in input_map]
    for step in path:
        if drawn_map[step[0]][step[1]] == "^":
            continue
        drawn_map[step[0]][step[1]] = "I" if draw_loop else "X"

    with open(file_name, "w") as file:
        for row in drawn_map:
            file.write("".join(row) + "\n")

    if draw_loop:
        return drawn_map

    result = sum([row.count("X") + row.count("^") for row in drawn_map])
    print("The amount of unique visited positions is", result)
    return drawn_map


start_point = find_start_point(map)
walk_map = map.copy()
path = walk(walk_map, start_point)
drawn_map = draw_path_on_map("06_walked.txt", walk_map, path[:-1], draw_loop=False)


# Assignment 2
def compute_loop_paths(
    input_map: list[list[str]],
    original_path: list[tuple[int, int]],
    start_point: tuple[int, int],
):
    n = find_map_size(input_map)
    number_of_loops = 0
    loop_creators = []
    for i, step in enumerate(set(original_path)):
        if i == 0:
            continue
        if i % 100 == 0:
            print(f"{i} / {len(set(original_path))}, {number_of_loops} loops")
        if step == start_point:
            continue
        loop_map = [[row[j] for j in range(n)] for row in input_map]
        loop_map[step[0]][step[1]] = "O"
        loop_path = walk(loop_map, start_point)
        if is_out_of_bounds(loop_path[-1], n):
            continue
        # draw_path_on_map("06_loop.txt", loop_map, loop_path[:-1], draw_loop=True)
        number_of_loops += 1
        loop_creators.append(step)
    print(loop_creators)
    print("The number of positions that result in a loop is", number_of_loops)


compute_loop_paths(map, path[:-1], start_point)
