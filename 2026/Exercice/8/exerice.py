import math
import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    return scans[0].split(": ")[1], int(scans[1].split(": ")[1]), int(scans[2].split(": ")[1])


def extend_password(curr_password, i):
    return curr_password + curr_password[i:2 * i + 1][::-1]


def solve(seed, start, length):
    curr_password = seed

    i = 0
    while len(curr_password) <= start + length:
        curr_password = extend_password(curr_password, i)
        i += 1

    return curr_password[start - 1:start - 1 + length]


def solve2(seed, start, length):
    start_offset = 10**14
    # idee/pb : le point de départ de lecture grandit en N, la longeur de curr_password en N^2 :
    # csq, une TRES grande partie de curr_password ne servira jamais pour génerer la partie utile qu'on lit à la fin

    # etape 1: on génère toute la partie qui servirai à generer la partie de lecture finale càd tout jusque 2*number
    number_of_step_needed = 0
    effective_length = len(seed)
    while effective_length < start_offset + start + length:
        effective_length += (number_of_step_needed + 1)
        number_of_step_needed += 1

    useful_part = seed
    i=0
    while len(useful_part) <= 2*number_of_step_needed:
        useful_part = extend_password(useful_part, i)
        i+=1

    #Attention, cas où la partie lu est à cheval sur 2 étapes non traité

    start_of_the_last_step_index = int(len(seed) + number_of_step_needed * (number_of_step_needed - 1) / 2)
    part_which_contains_the_final_answer = useful_part[number_of_step_needed-1:2*(number_of_step_needed-1)+1][::-1]

    return part_which_contains_the_final_answer[start_offset - start_of_the_last_step_index + start-1:start_offset - start_of_the_last_step_index + start-1 + length]



if __name__ == "__main__":
    seed, start, length = parse_input(scans)
    print(solve(seed, start, length))
    print(solve2(seed, start, length))
