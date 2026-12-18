import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")
Directions = ["U", "R", "D", "L"]


def get_forward_position(x, y, direction):
    if direction == "U":
        return (x, y - 1)
    elif direction == "R":
        return (x + 1, y)
    elif direction == "D":
        return (x, y + 1)
    elif direction == "L":
        return (x - 1, y)
    else:
        Exception("unexpected direction")


class Guard:
    def __init__(self, _direction, _x, _y):
        self.x = _x
        self.y = _y
        self.direction = _direction

    def __copy__(self):
        return Guard(self.direction, self.x, self.y)

    def simulate(self, obstacles):
        next_pos = get_forward_position(self.x, self.y, self.direction)
        if next_pos in obstacles:
            self.direction = Directions[(Directions.index(self.direction) + 1) % len(Directions)]
            return self.simulate(obstacles)
        else:
            self.x = next_pos[0]
            self.y = next_pos[1]
            return self


def parse_input(scans):
    obstacles = set()
    guard = Guard(Directions[0], 0, 0)
    for y, line in enumerate(scans):
        for x, char in enumerate(line):
            if char == '#':
                obstacles.add((x, y))
            if char == '^':
                guard.x = x
                guard.y = y
    return obstacles, guard


def get_all_positions_visited_no_loop(obstacles, guard, map_size):
    positions_visited = set()
    starting_position = (guard.x, guard.y)
    while 0 <= guard.x <= map_size[0] and 0 <= guard.y <= map_size[1]:
        positions_visited.add((guard.x, guard.y))
        guard.simulate(obstacles)
    return positions_visited


def is_loop(obstacles, guard, map_size):
    guard_states = set()

    while 0 <= guard.x <= map_size[0] and 0 <= guard.y <= map_size[1]:
        if (guard.x, guard.y, guard.direction) in guard_states:
            return True
        guard_states.add((guard.x, guard.y, guard.direction))
        guard.simulate(obstacles)

    return False


def solve(obstacles, guard):
    map_size = (max([obstacle[0] for obstacle in obstacles]), max([obstacle[1] for obstacle in obstacles]))
    positions_visited = get_all_positions_visited_no_loop(obstacles, guard, map_size)
    return len(positions_visited)


def solve2(obstacles, guard):
    map_size = (max([obstacle[0] for obstacle in obstacles]), max([obstacle[1] for obstacle in obstacles]))
    positions_visited = get_all_positions_visited_no_loop(obstacles, guard.__copy__(), map_size)
    s = 0
    for potential_obstacle_position in positions_visited:
        new_obstacles = obstacles.copy()
        new_obstacles.add(potential_obstacle_position)
        if is_loop(new_obstacles, guard.__copy__(), map_size):
            s += 1
    return s


if __name__ == "__main__":
    obstacles, guard = parse_input(scans)
    print(solve(obstacles, guard.__copy__()))
    print(solve2(obstacles, guard.__copy__()))
