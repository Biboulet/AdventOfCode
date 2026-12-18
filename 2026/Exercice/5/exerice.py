import itertools
import os
import sys
import unittest

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


class Button:

    def __init__(self, type, arg1=0, arg2=0):
        self.type = type
        self.arg1 = arg1
        self.arg2 = arg2


def parse_input(scans):
    buttons = []
    for raw_button in scans[0].split(" "):
        if len(raw_button) == 3:
            buttons.append(Button(0, int(raw_button[1])))
        elif raw_button[:2] == "[*":
            buttons.append(Button(1, int(raw_button[2])))
        elif raw_button[:2] == "[/":
            buttons.append(Button(2, int(raw_button[2])))
        elif raw_button == "[oct]":
            buttons.append(Button(4))
        elif raw_button == "[bksp]":
            buttons.append(Button(5))
        else:
            buttons.append(Button(3, int(raw_button[1]), int(raw_button[4])))

    return buttons


def octal(n):
    if n <= 7:
        return n
    else:
        return (n % 8) + 10 * octal(n // 8)


def simulate_button(curr_val, button):
    match button.type:
        case -1:
            return curr_val
        case 0:
            # append à gauche ou à droite pas clair, tester les 2
            if curr_val == 0:
                return button.arg1
            elif curr_val >= 1000:
                return curr_val
            else:

                return int(str(curr_val) + str(button.arg1))
        case 1:
            new_val = curr_val * button.arg1
            return new_val if new_val < 10 ** 4 else curr_val
        case 2:
            return curr_val // button.arg1
        case 3:
            return int(str(curr_val).replace(str(button.arg1), str(button.arg2)))
        case 4:
            new_val = octal(curr_val)
            return new_val if new_val<10**4 else curr_val
        case 5:
            if curr_val <= 9:
                return 0
            else:
                return int(str(curr_val)[:-1])


def simulate_sequence(button_sequence, buttons):
    curr_val = 0
    for curr_button_index in button_sequence:
        curr_val = simulate_button(curr_val, buttons[curr_button_index])
    return curr_val


def solve(buttons):
    reachables_numbers = set()
    # -1 corresponds to not pressing any buttons
    for button_sequence in itertools.product(range(-1, len(buttons)), repeat=3):
        reachables_numbers.add(simulate_sequence(button_sequence, buttons))
    return sum(reachables_numbers)


def solve2(buttons):
    reachables_numbers = set()
    # numbers that might lead to new_reachable numbers
    queue = [0]

    while len(queue) != 0:

        if len(reachables_numbers) >= 10**6:
            return sum(reachables_numbers)

        n = queue.pop()
        # we test every possible evolution of that number with our buttons
        for button in buttons:
            next_val = simulate_button(n, button)
            assert next_val < 10**5
            if next_val not in reachables_numbers:
                reachables_numbers.add(next_val)
                queue.append(next_val)

    return sum(reachables_numbers)


if __name__ == "__main__":
    buttons = parse_input(scans)
    print(solve2(buttons))


class Test(unittest.TestCase):
    def test_oct(self):
        self.assertEqual(173, octal(123))
        self.assertEqual(255, octal(173))
