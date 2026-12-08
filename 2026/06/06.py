import math
from itertools import combinations

from input06 import input
from input06test import input as test_input
from networkx import Graph, shortest_path


def make_grid_from_data(data: str) -> list[list[int]]:
    graph = build_graph(data)
    grid = make_grid_from_graph(graph)
    return grid


def build_graph(data: str) -> Graph:
    lines = data.splitlines()

    graph = Graph()

    for line in lines:
        light_id_str, connected_light_ids_str = line.split("-")
        light_id = int(light_id_str)
        graph.add_node(light_id)
        connected_light_ids = [int(light_id_str) for light_id_str in connected_light_ids_str.split(",")]

        for connected_light_id in connected_light_ids:
            graph.add_node(connected_light_id)
            graph.add_edge(light_id, connected_light_id)

    # import webbrowser
    # from pathlib import Path
    # from time import sleep

    # from ipysigma import Sigma

    # sigma_path = Path(__file__).parent / "graph.html"
    # Sigma(graph, raw_height="100vh", start_layout=True).to_html(sigma_path)
    # webbrowser.open(sigma_path.as_uri())
    # sleep(1)
    return graph


def make_grid_from_graph(graph: Graph) -> list[list[int]]:
    corner_nodes: set[int] = set()
    border_nodes: set[int] = set()
    inner_nodes: set[int] = set()
    for node in graph.nodes:
        if graph.degree[node] == 2:
            corner_nodes.add(node)
        elif graph.degree[node] == 3:
            border_nodes.add(node)
        else:
            inner_nodes.add(node)

    border_length = math.sqrt(len(graph.nodes))  # A grid of length n has n*n nodes
    border_length = int(border_length)
    border_paths: list[list[int]] = []
    for corner_node1, corner_node2 in combinations(corner_nodes, 2):
        path = shortest_path(graph, corner_node1, corner_node2)
        if len(path) != border_length:
            continue
        border_paths.append(list(path))
    assert border_length % 2 == 1, "Border length must be odd"

    first_border_path: list[int] = border_paths[0]
    opposite_border_path: list[int] = []
    for border_path in border_paths:
        if any(
            corner_node in {first_border_path[0], first_border_path[-1]}
            for corner_node in {border_path[0], border_path[-1]}
        ):
            continue
        opposite_border_path = border_path
    assert opposite_border_path is not None, "Opposing border paths not found"

    return make_grid_from_border_paths(graph, first_border_path, opposite_border_path)


def make_grid_from_border_paths(
    graph: Graph, first_border_path: list[int], opposite_border_path: list[int]
) -> list[list[int]]:
    # Make sure that the border paths are properly aligned
    if len(shortest_path(graph, first_border_path[0], opposite_border_path[0])) != len(first_border_path):
        opposite_border_path = opposite_border_path[::-1]
    assert len(shortest_path(graph, first_border_path[0], opposite_border_path[0])) == len(first_border_path)

    grid: list[list[int]] = []
    for index in range(len(first_border_path)):
        perpendicular_path = shortest_path(graph, first_border_path[index], opposite_border_path[index])
        grid.append(perpendicular_path)
    return grid


def find_middle_light(grid: list[list[int]]) -> int:
    grid_length = len(grid)
    midpoint_index = grid_length // 2
    return grid[midpoint_index][midpoint_index]


test_grid = make_grid_from_data(test_input)
test_middle_light = find_middle_light(test_grid)
assert test_middle_light == 6, f"Expected 6 but got {test_middle_light}"

full_grid = make_grid_from_data(input)
print("The middle light ID is", find_middle_light(full_grid))

# ----------------------------------------------


def determine_2026_coordinates(grid: list[list[int]]) -> tuple[float, float]:
    coordinates: dict[int, tuple[int, int]] = {}
    for row_index, line in enumerate(grid):
        for column_index, light_id in enumerate(line):
            if light_id not in {1, 2, 3, 2026}:
                continue
            coordinates[light_id] = (row_index, column_index)

    delta_1_to_2 = calculate_delta(coordinates[1], coordinates[2])

    new_coordinates: dict[int, tuple[int, int]] = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }

    new_delta_1_to_2 = calculate_delta(new_coordinates[1], new_coordinates[2])
    sign_change = (new_delta_1_to_2[0] / delta_1_to_2[0], new_delta_1_to_2[1] / delta_1_to_2[1])

    transformation_deltas: set[tuple[float, float]] = set()
    for light_id, old_coordinates in coordinates.items():
        if light_id == 2026:
            continue
        transformation_deltas.add(calculate_delta(old_coordinates, new_coordinates[light_id], sign_change))
    assert len(transformation_deltas) == 1
    transformation_delta = next(iter(transformation_deltas))
    return (
        sign_change[0] * coordinates[2026][0] + transformation_delta[0],
        sign_change[1] * coordinates[2026][1] + transformation_delta[1],
    )


def calculate_delta(
    old_coordinates: tuple[int, int], new_coordinates: tuple[int, int], sign_change: tuple[float, float] = (1.0, 1.0)
) -> tuple[float, float]:
    return (
        new_coordinates[0] - sign_change[0] * old_coordinates[0],
        new_coordinates[1] - sign_change[1] * old_coordinates[1],
    )


print("The transformed coordinates of ID 2026 are", determine_2026_coordinates(full_grid))
