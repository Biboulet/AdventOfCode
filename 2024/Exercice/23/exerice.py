import os
import sys

sys.path.append(os.getcwd())
import utils
import re

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    G={}
    for line in scans:
        args = line.split("-")
        if args[0] not in G.keys():
            G[args[0]] = {args[1]}
        else:
            G[args[0]].add(args[1])

        if args[1] not in G.keys():
            G[args[1]] = {args[0]}
        else:
            G[args[1]].add(args[0])

    return G


def encode_grp(group):
    res = ""
    for ele in sorted(list(group)):
        res += ele + ","
    return res


def get_trios(G):
    trios = set()
    for curr_node in G.keys():

        for n1 in G[curr_node]:
            for n2 in G[curr_node]:
                if n2 == n1:
                    continue

                if n2 in G[n1]:
                    trios.add(encode_grp({curr_node, n1, n2}))
    return trios


def solve1(G):
    trio = get_trios(G)

    #filtre obsolète blc
    res = filter(lambda ele: (("t" == ele[0][0]) or ("t" == ele[1][0]) or ("t" == ele[2][0])), trio)

    return len([a for a in res])

maximal_sets = set()
explored_sets = set()

def get_all_maximum_groups(curr_grp, G):
    available = set.intersection(*[G[ele] for ele in curr_grp])

    if curr_grp in explored_sets:
        return

    for maximal_set in maximal_sets:
        if available.issubset(maximal_set):
            explored_sets.add(frozenset(curr_grp))
            maximal_sets.add(frozenset(curr_grp.union(available)))
            return

    if len(available) == 0:
        explored_sets.add(frozenset(curr_grp))
        maximal_sets.add(frozenset(curr_grp))
        return

    for n in available:
        new_grp = curr_grp.copy()
        new_grp.add(n)
        get_all_maximum_groups(new_grp, G)

    explored_sets.add(frozenset(curr_grp))




def get_maximal_sets(G):
    for starter in G.keys():
        get_all_maximum_groups({starter}, G)
        print("a")

    return [encode_grp(ele) for ele in maximal_sets]


def solve2(G):

    groups_list = get_maximal_sets(G)
    print(len(maximal_sets))
    k = lambda s: len(s)
    return sorted(groups_list, key=k, reverse=True)[0][:-1]


if __name__ == "__main__":
    G = parse_input(scans)
    print(solve2(G))
