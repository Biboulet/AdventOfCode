import os
import sys
sys.path.append(os.getcwd())
import utils
import re
import itertools

scans = utils.read_file(os.getcwd() + "\\input.txt")

class Update:
    def __init__(self, _pages):
        self.pages = _pages

    def is_valid(self, rules):
        return all([rule.rule_is_valid(self.pages) for rule in rules])

    def order(self, rules):
        ordered_list = []
        for page in self.pages:
            for i in range(len(ordered_list)+1):
                curr_list = ordered_list.copy()
                curr_list.insert(i, page)
                if Update(curr_list).is_valid(rules):
                    ordered_list = curr_list
                    break
        return Update(ordered_list)


class Rule:
    def __init__(self,_a,_b):
        self.a = _a
        self.b = _b

    def rule_is_valid(self, pages):
        if self.a not in pages or self.b not in pages:
            return True
        a_index = pages.index(self.a)
        b_index = pages.index(self.b)
        return a_index < b_index


def parse_input(scans):
    rules = []
    updates = []
    middle_point = scans.index("")
    for line in scans[:middle_point]:
        nums = line.split("|")
        rules.append(Rule(int(nums[0]), int(nums[1])))
    for line in scans[middle_point+1:]:
        updates.append(Update([int(val) for val in line.split(",")]))
    return rules, updates

def solve(rules, updates):
    s=0
    for update in updates:
        if update.is_valid(rules):
            s+=update.pages[len(update.pages)//2]
    return s


def solve2(rules, updates):
    s = 0
    for update in updates:
        if not update.is_valid(rules):
            ordered_update = update.order(rules)
            s += ordered_update.pages[len(ordered_update.pages) // 2]
    return s


if __name__ == "__main__":
    rules, updates = parse_input(scans)
    print(solve(rules, updates))
    print(solve2(rules, updates))

