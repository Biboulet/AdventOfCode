import os
import sys

sys.path.append(os.getcwd())
import utils
import re
import itertools

scans = utils.read_file(os.getcwd() + "\\input.txt")


def parse_input(scans):
    starting_secret_numbers = []
    for line in scans:
        starting_secret_numbers.append(int(line))

    return starting_secret_numbers


def prune(num):
    return num & ((1 << 24) - 1)


def mix(num, s_num):
    return num ^ s_num


def compute_next_secret_num(s_num):
    s_num2 = prune(mix(s_num << 6, s_num))
    s_num3 = prune(mix(s_num2 >> 5, s_num2))
    s_num4 = prune(mix(s_num3 << 11, s_num3))
    return s_num4


def solve(starting_secret_numbers, N):
    curr_secret_numbers = starting_secret_numbers
    for i in range(N):
        new_secret_numbers = []
        for s_num in curr_secret_numbers:
            new_secret_numbers.append(compute_next_secret_num(s_num))
        curr_secret_numbers = new_secret_numbers

    return sum(curr_secret_numbers)


def get_digits(starting_secret_numbers, N, M):
    Digits = [[] for i in range(M)]
    for i in range(M):
        Digits[i].append(starting_secret_numbers[i] % 10)

    curr_secret_numbers = starting_secret_numbers
    for j in range(N):
        new_secret_numbers = []
        for s_num in curr_secret_numbers:
            new_secret_numbers.append(compute_next_secret_num(s_num))
        curr_secret_numbers = new_secret_numbers
        for i in range(M):
            Digits[i].append(curr_secret_numbers[i] % 10)

    return Digits


def get_banana_price_in_seq(digit_seq, combination, N):
    for j in range(4, N):
        if ((digit_seq[j - 3] - digit_seq[j - 4]) == combination[0] and
                (digit_seq[j - 2] - digit_seq[j - 3]) == combination[1] and \
                (digit_seq[j - 1] - digit_seq[j - 2]) == combination[2] and \
                (digit_seq[j] - digit_seq[j - 1]) == combination[3]):
            return digit_seq[j]
    return 0


def get_banana_count(Digits, combination, N, M):
    banana_count = 0
    for i in range(M):
        banana_count += get_banana_price_in_seq(Digits[i], combination, N)
    return banana_count


def get_possible_sequences(Digits, N, M):
    s = set()
    for m in range(M):
        for i in range(3, N):
            curr_seq = ((Digits[m][i - 3] - Digits[m][i - 4]), (Digits[m][i - 2] - Digits[m][i - 3]),
                        (Digits[m][i - 1] - Digits[m][i - 2]), (Digits[m][i] - Digits[m][i - 1]))
            s.add(curr_seq)

    return s


def solve2(starting_secret_numbers, N):
    M = len(starting_secret_numbers)
    # Digit[i][j] donne le j-ième digit du i-ème singe (matrice M*N)
    Digits = get_digits(starting_secret_numbers, N, M)



    D={}
    for k in itertools.product(range(-9,10), repeat=4):
        D[k]=0

    print("ini finished")

    for m in range(M):

        curr_monkey_sequences = set()
        for i in range(3, N):
            curr_seq = ((Digits[m][i - 3] - Digits[m][i - 4]), (Digits[m][i - 2] - Digits[m][i - 3]),
                        (Digits[m][i - 1] - Digits[m][i - 2]), (Digits[m][i] - Digits[m][i - 1]))

            if curr_seq in curr_monkey_sequences:
                continue
            curr_monkey_sequences.add(curr_seq)
            D[curr_seq]+= Digits[m][i]

    return max(D.values())


if __name__ == "__main__":
    starting_secret_numbers = parse_input(scans)

    print(solve2(starting_secret_numbers, 2000))
