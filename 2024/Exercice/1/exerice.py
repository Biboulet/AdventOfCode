import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")

def parse_input(text):
    L1 = []
    L2 = []
    for line in text:
        args = line.split("   ")
        L1.append(int(args[0]))
        L2.append(int(args[1]))
    return L1, L2


def solve(L1, L2):
    L_ext1 = sorted(L1)
    L_ext2 = sorted(L2)
    return sum([abs(L_ext1[i] - L_ext2[i]) for i in range(len(L1))])


def solve2(L1, L2):
    s = 0
    for x in L1:
        for i in range(len(L2)):
            if x == L2[i]:
                s += x
    return s


if __name__ == "__main__":
    print(scans)
    L1,L2 = parse_input(scans)
    print(solve(L1,L2))
    print(solve2(L1, L2))

