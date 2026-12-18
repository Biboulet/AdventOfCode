import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def solve(scans):

    D=dict()
    for line in scans:
        n = int(line)
        if n in D.keys():
            D[n]+=1
        else:
            D[n]=1

    L= sorted(D.items(), key=lambda x:x[1], reverse=True)
    return L[0][0]*L[1][0]*L[2][0]


def solve2(scans):

    D=dict()
    for line in scans:
        n = int(line)
        if n in D.keys():
            D[n]+=1
        else:
            D[n]=1

    L= sorted(D.items(), key=lambda x:x[1])
    return L[0][0]*L[1][0]*L[2][0]



if __name__ == "__main__":
    print(solve2(scans))


