import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


class Gate:
    def __init__(self, input1, input2, output, type):
        self.input1 = input1
        self.input2 = input2
        self.output = output
        self.type = type

    def compute_output(self, var_values):
        if self.type == "AND":
            return var_values[self.input1] & var_values[self.input2]
        if self.type == "OR":
            return var_values[self.input1] | var_values[self.input2]
        if self.type == "XOR":
            return var_values[self.input1] ^ var_values[self.input2]

    def is_ready(self, var_values):
        return var_values[self.input1] is not None and var_values[self.input2] is not None


def parse_input(scans):
    parsing_gates = False
    var_values = dict()
    gates = []

    for line in scans:
        if line == "":
            parsing_gates = True
            continue

        if not parsing_gates:
            args = line.split(": ")
            var_values[args[0]] = int(args[1])

        else:
            arg1 = line.split(" -> ")
            arg2 = arg1[0].split(" ")

            var_values[arg1[1]] = None
            gates.append(Gate(arg2[0], arg2[2], arg1[1], arg2[1]))

    return var_values, gates


def get_next_available_gate(gates, var_values):
    for gate in gates:
        if gate.is_ready(var_values):
            return gate
    return None


def simulate(var_values, gates):

    curr_gate = get_next_available_gate(gates, var_values)

    while curr_gate is not None:
        gates.remove(curr_gate)
        var_values[curr_gate.output] = curr_gate.compute_output(var_values)
        curr_gate = get_next_available_gate(gates, var_values)

    return var_values


def solve1(var_values, gates):
    var_values = simulate(var_values, gates)

    # borne sup a la main bellek
    count = 0
    for i in range(100):
        key = "z" + (str(i) if i >= 10 else "0" + str(i))

        if key not in var_values.keys():
            break

        count += var_values[key] * 2 ** i
    return count


if __name__ == "__main__":
    var_values, gates = parse_input(scans)
    print(len(gates))
    print(len(var_values.keys()))
    print(solve1(var_values, gates))
