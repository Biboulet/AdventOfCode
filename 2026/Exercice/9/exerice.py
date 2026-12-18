import copy
import os
import sys
import unittest

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    grid = [[None for y in range(len(scans))] for x in range(len(scans[0]))]

    for y, line in enumerate(scans):
        for x, char in enumerate(line):
            grid[x][y] = char
    return grid


def get_neighb_connection(grid, x, y):
    up, left, right, down = (-1, -1, -1, -1)

    if y == 0 or grid[x][y - 1] in "#-LJ":
        up = 0
    elif grid[x][y - 1] in "|F7":
        up = 1

    if x == 0 or grid[x - 1][y] in "#7|J":
        left = 0
    elif grid[x - 1][y] in "-FL":
        left = 1

    if x == len(grid) - 1 or grid[x + 1][y] in "#|FL":
        right = 0
    elif grid[x + 1][y] in "-7J":
        right = 1

    if y == len(grid[0]) - 1 or grid[x][y + 1] in "#-F7":
        down = 0
    elif grid[x][y + 1] in "|LJ":
        down = 1

    return up, left, right, down


def determine_trace(grid, x, y):
    # (up, left, right, down), 0 = no connection, 1 = connection, -1 = undetermined
    up, left, right, down = get_neighb_connection(grid, x, y)

    # |
    if (up == 1 and down == 1) or (left == 0 and right == 0):
        return "|"

    # -
    if (up == 0 and down == 0) or (left == 1 and right == 1):
        return "-"

    # 7
    if (left == 1 and down == 1) or (right == 0 and up == 0):
        return "7"

    # L
    if (right == 1 and up == 1) or (left == 0 and down == 0):
        return "L"

    # J
    if (left == 1 and up == 1) or (right == 0 and down == 0):
        return "J"

    # F
    if (right == 1 and down == 1) or (up == 0 and left == 0):
        return "F"
    return None


def print_time(trace, x, y):
    points = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    return points[trace] * (1 + y + 1000 * x)


def valid_neighbour(x, y, grid):
    valid_neighbour = []
    if x != 0:
        valid_neighbour.append((x - 1, y))
    if x != len(grid) - 1:
        valid_neighbour.append((x + 1, y))
    if y != 0:
        valid_neighbour.append((x, y - 1))
    if y != len(grid[0]) - 1:
        valid_neighbour.append((x, y + 1))
    return valid_neighbour


def evaluate_grid_print_time(grid):
    height, width = (len(grid[0]), len(grid))
    return sum([print_time(grid[x][y], x, y) for x in range(width) for y in range(height)])


def fill_grid_partially(grid, prequeue=None):
    height, width = (len(grid[0]), len(grid))
    # coords that may lead to some modifs
    queue = [(x, y) for x in range(width) for y in range(height)] if prequeue is None else prequeue

    while len(queue) != 0:
        x, y = queue.pop()
        if grid[x][y] != ".":
            continue

        trace = determine_trace(grid, x, y)
        if trace is not None:
            grid[x][y] = trace

            for n_x, n_y in valid_neighbour(x, y, grid):
                if grid[n_x][n_y] == ".":
                    queue.append((n_x, n_y))


def solve(grid):
    fill_grid_partially(grid)
    return evaluate_grid_print_time(grid)


# a stronger version of the fonction above
def get_all_possible_trace(grid, x, y):
    possible_trace = []
    up, left, right, down = get_neighb_connection(grid, x, y)

    # -
    if up != 1 and left != 0 and right != 0 and down != 1:
        possible_trace.append("-")
    # |
    if up != 0 and left != 1 and right != 1 and down != 0:
        possible_trace.append("|")
    # 7
    if up != 1 and left != 0 and right != 1 and down != 0:
        possible_trace.append("7")
    # F
    if up != 1 and left != 1 and right != 0 and down != 0:
        possible_trace.append("F")
    # L
    if up != 0 and left != 1 and right != 0 and down != 1:
        possible_trace.append("L")
    # J
    if up != 0 and left != 0 and right != 1 and down != 1:
        possible_trace.append("J")

    return possible_trace


# check if an inner loop was added, starting from (x,y)
def get_next_case(x, y, previous_x, previous_y, trace):
    linked_coords = {"|": ((0, -1), (0, 1)),
                     "-": ((1, 0), (-1, 0)),
                     "F": ((0, 1), (1, 0)),
                     "L": ((0, -1), (1, 0)),
                     "J": ((0, -1), (-1, 0)),
                     "7": ((0, 1), (-1, 0))}

    if x + linked_coords[trace][0][0] != previous_x or y + linked_coords[trace][0][1] != previous_y:
        return x + linked_coords[trace][0][0], y + linked_coords[trace][0][1]

    return x + linked_coords[trace][1][0], y + linked_coords[trace][1][1]


def inner_loop_exists(grid, start_x, start_y):
    previous_x, previous_y = start_x, start_y
    i = 1
    x, y = get_next_case(start_x, start_y, previous_x, previous_y, grid[start_x][start_y])

    while (x, y) != (start_x, start_y):

        if grid[x][y] == ".":
            return False

        new_x, new_y = get_next_case(x, y, previous_x, previous_y, grid[x][y])
        previous_x, previous_y = x, y
        x, y = new_x, new_y
        i += 1

    return i < len(grid) * len(grid[0]) - 2


# backtracking method, returns all valid grid matching with the parameters if it exists
# the grid given in para is not necessarily solvable, but is valid
def fill_grid(grid, unresolved_points):

    if len(unresolved_points) == 0:
        return [grid]

    x, y = unresolved_points.pop()
    possible_trace = get_all_possible_trace(grid, x, y)
    if len(possible_trace) == 0:
        return []

    solutions_grid = []
    for trace in possible_trace:
        c_grid = copy.deepcopy(grid)
        c_grid[x][y] = trace
        fill_grid_partially(c_grid, valid_neighbour(x, y, c_grid))

        solutions_grid.extend(fill_grid(c_grid, unresolved_points.copy()))

    return solutions_grid


def get_clusters(grid):
    height, width = (len(grid[0]), len(grid))
    unresolved_points = set(filter(lambda coord: grid[coord[0]][coord[1]] == ".",
                                   [(x, y) for x in range(width) for y in range(height)]))
    clusters = []

    while len(unresolved_points) != 0:
        curr_cluster = set()

        sub_queue = [unresolved_points.pop()]
        while len(sub_queue) != 0:
            x, y = sub_queue.pop()
            curr_cluster.add((x, y))
            if (x, y) in unresolved_points:
                unresolved_points.remove((x, y))

            for n_x, n_y in valid_neighbour(x, y, grid):
                if grid[n_x][n_y] == "." and (n_x, n_y) not in curr_cluster:
                    sub_queue.append((n_x, n_y))

        clusters.append(curr_cluster)

    return clusters


def get_cluster_solution(cluster, grid):

    minX = max(0, min([x for (x,y) in cluster])-1)
    minY = max(0, min([y for (x, y) in cluster]) - 1)
    maxX = min(len(grid)-1, max([x for (x, y) in cluster]) + 1)
    maxY = min(len(grid[0])-1, max([y for (x, y) in cluster]) + 1)

    reduced_grid = []
    for x in range(maxX-minX+1):
        curr = []
        for y in range(maxY-minY+1):
            curr.append(grid[x+minX][y+minY])
        reduced_grid.append(curr)

    offseted_cluster = {(x-minX, y-minY) for (x,y) in cluster}
    grid_solutions = fill_grid(reduced_grid, offseted_cluster)

    # we reformat the sol: a dict assining a trace to a unresolved coord
    solutions = []
    for grid_sol in grid_solutions:
        solutions.append(dict([((minX+x, minY+y), grid_sol[x][y]) for (x, y) in offseted_cluster]))

    print(len(solutions))
    return solutions


def get_clusters_solution(clusters, grid):
    all_solution = []
    for cluster in clusters:

        all_solution.append(get_cluster_solution(cluster, grid))
        print("cluster solved !")
    return all_solution


def solve2(grid):
    fill_grid_partially(grid)
    # here we see that the undetermined trace are grouped by clusters
    # list of list of adjacent undetermined points
    clusters = get_clusters(grid)

    # clusters[i] is a list of all possible solution for the i-th cluster, where a solution is a set of ((x,y), trace)
    # a solution is said valid if it has no connection issues, and doesn't create inner loop with the already determined trace
    clusters_solutions = get_clusters_solution(clusters, grid)

    print(len(clusters_solutions))
    # we brut force the solution until we get the good one

    return evaluate_grid_print_time(filled_grid)


def print_grid(grid):
    for y in range(len(grid[0])):
        line = ""
        for x in range(len(grid)):
            line += grid[x][y]
        print(line)


if __name__ == "__main__":
    grid = parse_input(scans)
    print(solve(grid))
    print(solve2(grid))


class Test(unittest.TestCase):
    def test_loop(self):
        test_input1 = """F-7#F7
L-J...
F..JF.
L..7..
F.....
L-J#LJ""".splitlines()
        grid = parse_input(test_input1)
        self.assertTrue(inner_loop_exists(grid, 2, 1))

        test_input2 = """F-7#F7
L.J...
F..JF.
L..7..
F.....
L-J#LJ""".splitlines()
        grid2 = parse_input(test_input2)
        self.assertFalse(inner_loop_exists(grid2, 2, 1))

        test_input3 = """F-7#F7
L7|FJ|
FJLJFJ
L7F7L7
FJ|L7|
L-J#LJ""".splitlines()
        grid3 = parse_input(test_input3)
        self.assertFalse(inner_loop_exists(grid3, 2, 1))
