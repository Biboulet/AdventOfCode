import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


class Location_Hint:
    # 0 = offset, 1 = between, arg2 = offset_value or second location depending on the type, 2 = saute mouton (arg1 saute au dessus de arg2 donne location)
    def __init__(self, type, location, arg1, arg2=None):
        self.type = type
        self.location = location
        self.arg1 = arg1
        self.arg2 = arg2
        self.executed = False

    def is_ready(self, positions):
        # if already executed, not ready anymore
        if self.executed:
            return False

        if self.type == 0:
            return self.arg1 in positions.keys()
        else:
            return self.arg1 in positions.keys() and self.arg2 in positions.keys()

    def execute(self, positions):
        if self.type == 0:
            positions[self.location] = (positions[self.arg1][0] + self.arg2[0], positions[self.arg1][1] + self.arg2[1])
        elif self.type == 1:
            positions[self.location] = ((positions[self.arg1][0] + positions[self.arg2][0]) / 2,
                                        (positions[self.arg1][1] + positions[self.arg2][1]) / 2)
        else:
            positions[self.location] = (2 * positions[self.arg2][0] - positions[self.arg1][0],
                                        (2 * positions[self.arg2][1] - positions[self.arg1][1]))
        self.executed = True


def parse_input(scans):
    location_hints = []
    positions = {}

    for line in scans:
        if "at" in line:
            args = line.split(" is at ")
            coords = list(map(int, args[1].split(",")))
            positions[args[0]] = (coords[0], coords[1])
        elif "between" in line:
            args = line.split(" is between ")
            location_ext = args[1].split(" and ")
            location_hints.append(Location_Hint(1, args[0], location_ext[0], location_ext[1]))
        else:
            loc1 = line.split(" is ")[0]
            loc2 = line.split(" from ")[1]
            offset = list(map(int, line.split(" is ")[1].split(" from ")[0].split(",")))

            location_hints.append(Location_Hint(0, loc1, loc2, (offset[0], offset[1])))
    return location_hints, positions


def find_ready_to_exec_hint(location_hints, positions):
    for hint in location_hints:
        if hint.is_ready(positions):
            return hint

    return None


def solve(location_hints, positions):
    ready_to_exec_hint = find_ready_to_exec_hint(location_hints, positions)
    while ready_to_exec_hint is not None:
        ready_to_exec_hint.execute(positions)
        ready_to_exec_hint = find_ready_to_exec_hint(location_hints, positions)

    return positions["SHOVEL"]


def add_hidden_hints(location_hints):
    for hint in location_hints.copy():

        if hint.type == 0:
            location_hints.append(Location_Hint(0, hint.type, hint.location, (-hint.arg2[0], -hint.arg2[1])))

        if hint.type == 1:
            location_hints.append(Location_Hint(2, hint.arg1, hint.arg2, hint.location))
            location_hints.append(Location_Hint(2, hint.arg2, hint.arg1, hint.location))


def solve2(location_hints, positions):
    add_hidden_hints(location_hints)
    ready_to_exec_hint = find_ready_to_exec_hint(location_hints, positions)

    i=0
    while ready_to_exec_hint is not None:
        i+=1
        print(i, len(location_hints))
        ready_to_exec_hint.execute(positions)
        ready_to_exec_hint = find_ready_to_exec_hint(location_hints, positions)


    return positions["X"]


if __name__ == "__main__":
    location_hints, positions = parse_input(scans)
    print(solve2(location_hints, positions))
