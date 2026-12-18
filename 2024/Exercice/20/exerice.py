import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    start = (0, 0)
    end = (0, 0)
    road = set()

    for y, line in enumerate(scans):
        for x, char in enumerate(line):
            if char == "#":
                continue
            elif char == "S":
                start = (x, y)
            elif char == "E":
                end = (x, y)

            road.add((x, y))

    return start, end, road


# returns the full path in order as a list of coords
def get_next_square(curr_square, remaining_road):
    x, y = curr_square

    for c_x, c_y in remaining_road:
        if (abs(x - c_x) == 1 and y == c_y) or (abs(y - c_y) == 1 and c_x==x):
            return c_x, c_y
    raise Exception("next square not found")


def get_path(start, end, road):
    remaining_road = road.copy()
    path = [start]
    curr_square = start
    remaining_road.remove(start)

    while curr_square != end:
        next_square = get_next_square(curr_square, remaining_road)
        remaining_road.remove(next_square)

        path.append(next_square)
        curr_square = next_square

    return path

def man_dist(x1,y1,x2,y2):
    return abs(x1-x2) + abs(y1-y2)

def solvep1(start, end, road):
    path = get_path(start, end, road)
    count = 0

    for i,(x1,y1) in enumerate(path):
        for j,(x2,y2) in enumerate(path):
            if j <= i+2:
                continue

            if man_dist(x1,y1,x2,y2) ==2:
                if (j-i-2)>=100:
                    count+=1

    return count

def solvep2(start, end, road):
    path = get_path(start, end, road)
    count = 0

    for i,(x1,y1) in enumerate(path):
        for j,(x2,y2) in enumerate(path):
            if j <= i+2:
                continue

            dist = man_dist(x1,y1,x2,y2)
            if dist <= 20:
                time_saved = j-i-dist
                if time_saved>=100:
                    count+=1

    return count

if __name__ == "__main__":
    start, end, road = parse_input(scans)
    print(solvep2(start, end, road))
