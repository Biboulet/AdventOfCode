import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def solve(instruction):
    waypoint = "roygbv"
    pos = "r"
    D = 0
    for next_color in instruction:
        D += ((waypoint.index(next_color) - waypoint.index(pos) - 1) % len(waypoint)) + 1
        pos = next_color

    return D


# fails if not every color is present
def solve2(instr):
    N = len("roygbv")
    color_count = dict((color, 0) for color in "roygbv")
    for letter in instr:
        color_count[letter] += 1
    return sum([N * v for v in color_count.values()]) - N + 1


if __name__ == "__main__":
    print(solve2(scans[0]))
