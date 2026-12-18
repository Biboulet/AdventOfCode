import math
import os
import sys
sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")

Numerical_Pad = [[7,8,9],
                 [4,5,6],
                 [1,2,3],
                 [None,0,-1]]

def get_button_pos_num(b1):
    if b1 == -1:
        return (3,2)
    if b1 == 0:
        return (3,1)

    x= 2-((b1-1)//3)
    y= (b1-1)%3
    return x,y

def sequence_to_press_b2_from_b1_num(b1, b2):
    x1,y1 = get_button_pos_num(b1)
    x2,y2 = get_button_pos_num(b2)

    vertical_seq = ( "v" if (x2 > x1) else "^") * abs(x2-x1)
    horizontal_seq = (">" if y2>y1 else "<")*abs(y2-y1)

    #Pour ne pas survoler None
    if x1 != 0:
        return  vertical_seq+horizontal_seq+"A"
    else:
        return horizontal_seq+vertical_seq+"A"



Directional_Pad = [[None, "^", "A",],
                   ["<","v",">"]]


def get_button_pos_dir(b):
    if b == "^":
        return (0, 1)
    if b == "A":
        return (0, 2)
    if b == "<":
        return (1, 0)
    if b == "v":
        return (1, 1)
    if b == ">":
        return (1, 1)


def sequence_to_press_b2_from_b1_dir(b1, b2):
    x1, y1 = get_button_pos_dir(b1)
    x2, y2 = get_button_pos_dir(b2)

    vertical_seq = ("v" if (x2 > x1) else "^") * abs(x2 - x1)
    horizontal_seq = (">" if y2 > y1 else "<") * abs(y2 - y1)

    # Pour ne pas survoler None
    if y1 == 1:
        return horizontal_seq + vertical_seq + "A"
    else:
        return vertical_seq + horizontal_seq + "A"




def sequence_to_type_sequence(sequence):
    total_seq = ""
    curr_button = "A"
    for b in sequence:
        total_seq += sequence_to_press_b2_from_b1_dir(curr_button, b)
        curr_button = b

    return total_seq


def get_numerical_sequence(code):
    total_seq = ""
    curr_button = -1
    for b in code:
        total_seq += sequence_to_press_b2_from_b1_num(curr_button, b)
        curr_button = b

    return total_seq



def parse_input(input_text):
    codes = []
    for line in input_text:
        curr_code = []
        for num in line[:-1]:
            curr_code.append(ord(num)-48)
        curr_code.append(-1)
        codes.append(curr_code)
    return codes

def solve(codes, num_of_indirect_robots):
    score = 0

    for code in codes:
        numeric_part = 100*code[0]+10*code[1]+code[2]
        num_sequence = get_numerical_sequence(code)
        print(num_sequence)
        sequence = num_sequence
        for i in range(num_of_indirect_robots):
            sequence = sequence_to_type_sequence(sequence)
            print(sequence)


        score +=numeric_part*len(sequence)

    return score
if __name__ == "__main__":

    codes = parse_input(scans)
    print(solve(codes,3))

