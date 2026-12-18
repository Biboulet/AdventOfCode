import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")

def parse_input(text):
    L1 = []
    for line in text:
        args = line.split(" ")
        sub_list = []
        for ele in args:
            sub_list.append(int(ele))
        L1.append(sub_list)
    return L1

def croissant(L):
    for i in range(len(L ) -1):
        if L[ i +1 ] -L[i ]<=0:
            return False
    return True

def decroissant(L):
    for i in range(len(L ) -1):
        if L[ i +1 ] -L[i ]>=0:
            return False
    return True

def pente_non_abberante(L):
    safe = True
    for i in range(len(L ) -1):
        if abs(L[i ] -L[ i +1] ) >3:
            safe = False
    return safe

def is_safe(ele):
    return pente_non_abberante(ele) and (croissant(ele) or decroissant(ele))


def solve(L):
    s=0
    for ele in L:
        if is_safe(ele):
            s+=1
    return s


def solve2(L):
    s = 0
    for ele in L:
        if is_safe(ele) or any([is_safe(ele[:i] + ele[i+1:]) for i in range(len(ele))]):
            s += 1
    return s



if __name__ == "__main__":
    text_input = parse_input(scans)
    print(solve(text_input))
    print(solve2(text_input))

