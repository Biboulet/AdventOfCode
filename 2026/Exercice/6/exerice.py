import os
import sys

sys.path.append(os.getcwd())
import utils
import re
import numpy as np

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    neighbours = {}
    for line in scans:
        args = line.split("-")
        left_id = int(args[0])
        if left_id not in neighbours.keys():
            neighbours[left_id] = set()

        for curr_neigh in map(int, args[1].split(",")):
            if curr_neigh not in neighbours.keys():
                neighbours[curr_neigh] = set()

            neighbours[curr_neigh].add(left_id)
            neighbours[left_id].add(curr_neigh)

    return neighbours


def graph_dist(n1, n2, graph):
    # parcours en largeur
    seen = {n1}
    father = {}
    father[n1] = None

    dists = {}
    for id in graph.keys():
        dists[id] = 10 ** 5
    dists[n1] = 0

    queue = [n1]

    while len(queue) >= 0:
        curr = queue.pop(0)
        if curr == n2:
            return dists[n2], father

        for neighbour in graph[curr]:
            if neighbour not in seen:
                queue.append(neighbour)
                dists[neighbour] = dists[curr] + 1
                father[neighbour] = curr
                seen.add(neighbour)

    return None


# returns the size of the n*n grid, and the 3 ids (a,b,c) of the corners such that:
# a b
# c
def get_size_and_corners(graph):
    corners = []
    for id in graph.keys():
        if len(graph[id]) == 2:
            corners.append(id)
            if len(corners) == 3:
                break

    d1, _ = graph_dist(corners[0], corners[1], graph)

    d2, _ = graph_dist(corners[0], corners[2], graph)

    graph_size = min(d1, d2) + 1
    # 0-1 est l'hypothénuse
    if d1 > d2:
        return graph_size, (corners[2], corners[0], corners[1])
    if d2 > d1:
        return graph_size, (corners[1], corners[0], corners[2])
    else:
        return graph_size, (corners[0], corners[1], corners[2])


def unfold_graph(graph):
    size, (c1, c2, c3) = get_size_and_corners(graph)

    unfolded_graph = [[None for i in range(size)] for j in range(size)]
    id_to_grid_pos = {}

    # we fill the top row of the grid
    _, fathers = graph_dist(c1, c2, graph)
    previous = c2
    for i in range(size):
        unfolded_graph[size - 1 - i][0] = previous
        id_to_grid_pos[previous] = (size - 1 - i, 0)
        previous = fathers[previous]

    # we fill the first collumn
    _, fathers = graph_dist(c1, c3, graph)
    previous = c3
    for i in range(size):
        unfolded_graph[0][size - 1 - i] = previous
        id_to_grid_pos[previous] = (0, size - 1 - i)
        previous = fathers[previous]

    # we fill the rest, the left and the top of the curr square we are looking at is known
    for y in range(1, size):
        for x in range(1, size):
            id = graph[unfolded_graph[x - 1][y]].intersection(graph[unfolded_graph[x][y - 1]]).symmetric_difference(
                {unfolded_graph[x - 1][y - 1]}).pop()
            unfolded_graph[x][y] = id
            id_to_grid_pos[id] = (x, y)
    return size, unfolded_graph, id_to_grid_pos


def solve(graph):
    size, unfolded_graph, id_to_grid_pos = unfold_graph(graph)
    return unfolded_graph[size // 2][size // 2]


def is_well_rotated(D):
    return (D[2][0] - D[1][0], D[2][1] - D[1][1]) == (29 - 47, 59 - 30) and \
           (D[3][0] - D[1][0], D[3][1] - D[1][1]) == (56 - 47, 35 - 30) and \
           (D[2][0] - D[3][0], D[2][1] - D[3][1]) == (29 - 56, 59 - 35)


def rotate_matrix(M, n):
    return [[M[n - 1 - j][i] for j in range(n)] for i in range(n)]


def rotate_well(size, unfolded_graph, id_to_grid_pos):
    while not is_well_rotated(id_to_grid_pos):
        unfolded_graph = rotate_matrix(unfolded_graph, size)
        for x in range(size):
            for y in range(size):
                id_to_grid_pos[unfolded_graph[x][y]] = (x, y)


def solve2(graph):
    size, unfolded_graph, id_to_grid_pos = unfold_graph(graph)
    rotate_well(size, unfolded_graph, id_to_grid_pos)
    return id_to_grid_pos[2026][0] + 47 - id_to_grid_pos[1][0], id_to_grid_pos[2026][1] + 30 - id_to_grid_pos[1][1]


if __name__ == "__main__":
    graph = parse_input(scans)
    print(solve2(graph))
