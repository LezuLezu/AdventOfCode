
import numpy as np
from collections import deque
from math import isqrt

test_data = "AdventOfCode/2026/Day_06/test_data.txt"
real_data = "AdventOfCode/2026/Day_06/data.txt"


def getData(data_path):
    connections = {}
    with open(data_path, "r") as file:
        data = file.read().splitlines()
    for line in data:
        light, connected_lights = line.split("-")
        connections[light] = connected_lights.split(",")
    return connections


def bidrectional_connections(data):
    connections = {}

    for light, connected_lights in data.items():
        if light not in connections:
            connections[light] = set()
        for connected_light in connected_lights:
            connections[light].add(connected_light)
            if connected_light not in connections:
                connections[connected_light] = set()
            connections[connected_light].add(light)
    return connections


def find_center(connections):
    centers = []
    for light, connected_lights in connections.items():
        if len(connected_lights) == 4:
            centers.append(light)
    return centers


def find_corners(connections):
    corners = []
    for light, connected_lights in connections.items():
        if len(connected_lights) == 2:
            corners.append(light)
    return corners


def find_distances(connections, start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in connections[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


def create_grid(connections):
    side_length = isqrt(len(connections))

    if side_length * side_length != len(connections):
        raise ValueError("The number of lights is not a square")

    corners = find_corners(connections)

    if len(corners) != 4:
        raise ValueError("Expected exactly four corners")

    corner_a = corners[0]
    distances_a = find_distances(connections, corner_a)

    adjacent_corners = [
        corner for corner in corners
        if corner != corner_a
        and distances_a[corner] == side_length - 1
    ]

    corner_b, corner_c = adjacent_corners

    distances_b = find_distances(connections, corner_b)
    distances_c = find_distances(connections, corner_c)

    grid = np.zeros((side_length, side_length), dtype=int)

    for light in connections:
        distance_a = distances_a[light]
        distance_b = distances_b[light]
        distance_c = distances_c[light]

        row = (side_length - 1 + distance_a - distance_c) // 2
        col = (side_length - 1 + distance_a - distance_b) // 2

        grid[row, col] = int(light)

    return grid


def part1(data):
    connections = bidrectional_connections(data)
    grid = create_grid(connections)

    middle = len(grid) // 2
    return grid[middle, middle]


def part2(data):
    connections = bidrectional_connections(data)
    grid = create_grid(connections)

    position_1 = np.argwhere(grid == 1)[0]
    position_2 = np.argwhere(grid == 2)[0]
    position_3 = np.argwhere(grid == 3)[0]

    position_2026 = np.argwhere(grid == 2026)[0]

    coordinate_1 = np.array([47, 30])
    coordinate_2 = np.array([29, 59])
    coordinate_3 = np.array([56, 35])

    orientations = [
        np.array([[1, 0], [0, 1]]),
        np.array([[1, 0], [0, -1]]),
        np.array([[-1, 0], [0, 1]]),
        np.array([[-1, 0], [0, -1]]),
        np.array([[0, 1], [1, 0]]),
        np.array([[0, 1], [-1, 0]]),
        np.array([[0, -1], [1, 0]]),
        np.array([[0, -1], [-1, 0]])
    ]

    for orientation in orientations:
        offset = coordinate_1 - orientation @ position_1

        result_2 = orientation @ position_2 + offset
        result_3 = orientation @ position_3 + offset

        if np.array_equal(result_2, coordinate_2) and np.array_equal(result_3, coordinate_3):
            result_2026 = orientation @ position_2026 + offset

    if result_2026 is not None:
        return f"{result_2026[0]},{result_2026[1]}"



def main():
    print("Day 6; Obscured Airfield")

    data = getData(real_data)

    result = part1(data)
    print("Part 1:", result)

    result = part2(data)
    print("Part 2:", result)


if __name__ == "__main__":
    main()
