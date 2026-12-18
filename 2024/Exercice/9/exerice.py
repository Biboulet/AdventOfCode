# -*- coding: utf-8 -*-
import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")

#que la solution p2
class File:
    def __init__(self, _id, _position, _length):
        self.id = _id
        self.position = _position
        self.length = _length

def parse_input(input_):
    L = []
    pos=0
    for i in range(len(input_)):
        length = int(input_[i])
        if i % 2 == 0:
            L.append(File(i//2, pos, length))
        pos+=length

    return L


def find_all_free_space(L):
    O=[]
    for i in range(len(L)-1):
        file = L[i]
        next_file=L[i+1]
        length_in_between = next_file.position - (file.position+file.length)
        if length_in_between>0:
            O.append((file.position+file.length, length_in_between))
    return O


def solve(L):
    # (start, length)
    all_free_space = find_all_free_space(L)
    for i in range(1, len(L)+1):
        curr_file = L[-i]
        for (i, (start, length)) in enumerate(all_free_space):
            if start >= curr_file.position:
                break
            if length >= curr_file.length:
                curr_file.position = start
                all_free_space.remove((start, length))
                all_free_space.insert(i, (start+curr_file.length, length-curr_file.length))
                break
    return L


def score(L):
    S=0
    for file in L:
        S+=sum([file.id * i for i in range(file.position, file.position+file.length)])
    return S

def print_disk(disk):
    s = ["."] * max([file.position + file.length for file in disk])
    for file in disk:
        for k in range(file.position, file.position + file.length):
            s[k] = str(file.id)
    print(s)

if __name__ == "__main__":
    disk = parse_input(scans[0])
    solved_disk = solve(disk)
    print(score(solved_disk))
