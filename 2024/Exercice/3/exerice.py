import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def solve1(scans):
    s = 0
    for line in scans:
        for pattern in re.findall("mul\(\d+,\d+\)", line):
            nums = re.findall("\d+", pattern)
            s+= int(nums[0]) * int(nums[1])
    return s

def solve2(scans):
    s = 0
    do = True
    for line in scans:
        for i in range(len(line)):
            if line[i:i+4] == "do()":
                do = True
            elif line[i:i+7] == "don't()":
                do = False
            else:
                pattern = re.match("^(mul\(\d+,\d+\))", line[i:])
                if pattern is not None:
                    nums = re.findall("\d+", pattern[0])
                    s += (int(nums[0]) * int(nums[1]) * int(do))
    return s


if __name__ == "__main__":
    print(solve1(scans))
    print(solve2(scans))
    pass

