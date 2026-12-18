import os
import sys
import unittest

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def get_shortest_valid_instr(dammaged_barcode):
    for instr_length in range(1, len(dammaged_barcode) + 1):
        instr = ["x"] * instr_length
        solution_can_exist = True

        # we prefill our answer
        for i, char in enumerate(dammaged_barcode):
            if char == "?":
                continue

            char_instr = instr[i % len(instr)]
            if char_instr == "x":
                instr[i % len(instr)] = char
            elif char_instr != char:
                solution_can_exist = False
                break

        if solution_can_exist:
            return instr

    return None


def solve(scans):
    instruction_num = 0
    for dammaged_barcode in scans:
        best_instr = get_shortest_valid_instr(dammaged_barcode)
        instruction_num += len(best_instr)
    return instruction_num


def solve2(scans):
    return solve(["".join(scans)])


if __name__ == "__main__":
    print(solve2(scans))


class Test(unittest.TestCase):
    def test_shortest_instr(self):
        self.assertEqual(3, len(get_shortest_valid_instr("rgbrgbrgbr")))
        self.assertEqual(2, len(get_shortest_valid_instr("?rv")))
        self.assertEqual(5, len(get_shortest_valid_instr("o??v???y")))
        self.assertEqual(4, len(get_shortest_valid_instr("??bg?v??")))
        self.assertEqual(1, len(get_shortest_valid_instr("??b????")))
