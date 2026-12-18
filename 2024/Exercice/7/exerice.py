import os
import sys
sys.path.append(os.getcwd())
import utils
import re
import itertools



scans = utils.read_file(os.getcwd() + "\\input.txt")
class Equation:
    def __init__(self, _result, _args):
        self.result = _result
        self.args = _args

    def is_valid(self, with_concatenation):
        #True -> + ; False -> *
        operator_combinaison = itertools.product((True,False), repeat=len(self.args)-1)
        for curr_combinaison in operator_combinaison:
            s=self.args[0]
            for i in range(len(curr_combinaison)):
               if curr_combinaison[i]:
                   s+=self.args[i+1]
               else:
                   s*=self.args[i+1]
            if s == self.result:
                return True
        return False



def parse_input(scans):
    equations=[]
    for line in scans:
        line_arg = line.split(": ")
        equations.append(Equation(int(line_arg[0]), [int(val) for val in line_arg[1].split(" ")]))
    return equations


def solve(equations):
    s=0
    for equation in equations:
        if equation.is_valid(with_concatenation=False):
            s+=equation.result
    return s

def solve(equations):
    s=0
    for equation in equations:
        if equation.is_valid(with_concatenation=True):
            s+=equation.result
    return s

if __name__ == "__main__":
    equations = parse_input(scans)
    print(solve(equations))
    print(solve2(equations))
