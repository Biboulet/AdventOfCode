import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")
XMAS = "XMAS"


def forward_up_diagonal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y - 3 < 0 or x + 3 >= len(scans[0]):
        return False

    for i in range(len(XMAS)):
        if scans[y - i][x + i] != XMAS[i]:
            return False
    return True


def forward_down_diagonal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y + 3 >= len(scans) or x + 3 >= len(scans[0]):
        return False

    for i in range(len(XMAS)):
        if scans[y + i][x + i] != XMAS[i]:
            return False
    return True


def forward_horizontal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if x + 3 >= len(scans[0]):
        return False

    for i in range(len(XMAS)):
        if scans[y][x + i] != XMAS[i]:
            return False
    return True


def forward_vertical_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y + 3 >= len(scans):
        return False

    for i in range(len(XMAS)):
        if scans[y + i][x] != XMAS[i]:
            return False
    return True


def backward_up_diagonal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y - 3 < 0 or x - 3 < 0:
        return False

    for i in range(len(XMAS)):
        if scans[y - i][x - i] != XMAS[i]:
            return False
    return True


def backward_down_diagonal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y + 3 >= len(scans) or x - 3 < 0:
        return False

    for i in range(len(XMAS)):
        if scans[y + i][x - i] != XMAS[i]:
            return False
    return True


def backward_horizontal_match(scans, coord):
    x, y = (coord[0], coord[1])
    if x - 3 < 0:
        return False

    for i in range(len(XMAS)):
        if scans[y][x - i] != XMAS[i]:
            return False
    return True


def backward_vertical_match(scans, coord):
    x, y = (coord[0], coord[1])
    if y - 3 < 0:
        return False

    for i in range(len(XMAS)):
        if scans[y - i][x] != XMAS[i]:
            return False
    return True


def num_of_xmas(scans, coord):
    return int(forward_horizontal_match(scans, coord)) + int(
        forward_vertical_match(scans, coord)) + int(
        forward_up_diagonal_match(scans, coord)) + int(
        forward_down_diagonal_match(scans, coord)) + int(
        backward_horizontal_match(scans, coord)) + int(
        backward_vertical_match(scans, coord)) + int(
        backward_up_diagonal_match(scans, coord)) + int(
        backward_down_diagonal_match(scans, coord))


def solve(scans):
    s = 0
    for y in range(len(scans)):
        for x in range(len(scans[0])):
            s += num_of_xmas(scans, (x, y))
    return s


def is_x_mas_pattern(scans, coord):
    x, y = coord[0], coord[1]
    if x - 1 < 0 or y - 1 < 0 or x + 1 >= len(scans[0]) or y + 1 >= len(scans):
        return False
    top_left = scans[y - 1][x - 1]
    top_right = scans[y - 1][x + 1]
    bottom_left = scans[y + 1][x - 1]
    bottom_right = scans[y + 1][x + 1]

    return ((top_left == "M" and bottom_right == "S") or (top_left == "S" and bottom_right == "M")) and (
                (top_right == "M" and bottom_left == "S") or (top_right == "S" and bottom_left == "M"))


def solve2(scans):
    s = 0
    for y in range(len(scans)):
        for x in range(len(scans[0])):
            if scans[y][x] == "A":
                s += int(is_x_mas_pattern(scans, (x, y)))
    return s


if __name__ == "__main__":
    print(solve(scans))
    print(solve2(scans))
    pass
