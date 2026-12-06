import math
from itertools import combinations

from input06 import input
from input06test import input as test_input
from networkx import Graph, shortest_path


def find_middle_light(data: str) -> int:
    graph = build_graph(data)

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

    border_length = math.sqrt(len(graph.nodes))  # The total grid of length n has n*n nodes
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

    midway_point1, midway_point2 = (first_border_path[border_length // 2], opposite_border_path[border_length // 2])
    central_path = shortest_path(graph, midway_point1, midway_point2)

    return central_path[border_length // 2]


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
    # from ipysigma import Sigma
    # sigma_path = Path(__file__).parent / "graph.html"
    # Sigma(graph, height=600).to_html(sigma_path)
    # webbrowser.open(sigma_path.as_uri())
    return graph


test_middle_light = find_middle_light(test_input)
assert test_middle_light == 6, f"Expected 6 but got {test_middle_light}"

print("The middle light ID is", find_middle_light(input))

# ----------------------------------------------

"""
top right = (0,0)
bottom left = (-40, 40)
to left = -x
down = +y

1 = (-13,4)
2 = (-31,33)
3 = (-4,9)
2026 = (-28,24)

1* = (47,30)
2* = (29,59)
3* = (56,35)

delta1*-1 = (60,26)
delta2*-2 = (60,26)
delta3*-3 = (60,26)
delta2026*-2026 = (60,26)

1*    = 1    + delta1*-1       = (-13,4)  + (60,26) = (47,30)
2026* = 2026 + delta2026*-2026 = (-28,24) + (60,26) = (32,50)
"""
