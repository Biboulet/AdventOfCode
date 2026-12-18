import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    trees = set()

    for y, line in enumerate(scans):
        for x, char in enumerate(line):
            if char == "#":
                trees.add((x, y))

    return trees, (max([x for (x, y) in trees])+1, max([y for (x, y) in trees])+1)


#no need to check top left
def square_exists(x_top_corner, y_top_corner, size, trees):

    return (x_top_corner+size, y_top_corner) in trees and (x_top_corner, y_top_corner+size) in trees and (x_top_corner+size, y_top_corner+size) in trees


def solve(trees, grid_size):
    X_size, Y_size = grid_size
    #brut force
    square_count=0
    for y_top_corner in range(Y_size):
        for x_top_corner in range(X_size):
            if (x_top_corner, y_top_corner) not in trees:
                continue

            for size in range(1, (min((Y_size-y_top_corner), (X_size-x_top_corner))-1)+1):

                if square_exists(x_top_corner,y_top_corner,size,trees):
                    square_count+=1

    return square_count


#no need to check top left
def square_exists_with_rotation(x_top_corner, y_top_corner, size, rotation, trees):
    return (x_top_corner + size - rotation, y_top_corner + rotation) in trees and \
           (x_top_corner-rotation, y_top_corner + size - rotation) in trees and \
           (x_top_corner + size - 2*rotation, y_top_corner + size) in trees


def solve2(trees, grid_size):
    X_size, Y_size = grid_size
    # brut force
    square_count = 0
    for y_top_corner in range(Y_size):
        for x_top_corner in range(X_size):
            if (x_top_corner, y_top_corner) not in trees:
                continue

            for size in range(1, Y_size):
                for rotation in range(size):

                    if square_exists_with_rotation(x_top_corner, y_top_corner, size,rotation, trees):
                        square_count += 1

    return square_count


if __name__ == "__main__":
    trees, grid_size = parse_input(scans)
    print(solve2(trees,grid_size))
