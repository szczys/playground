import math

def load_input(filename) -> list:
    with open(filename, 'r') as f:
        in_data = f.read().splitlines()
    return in_data


def single_char_or_wild(c: list) -> bool:
    test_s = ''.join(c)
    return 1 >= len(set(test_s.replace('?','')))


def list_members_are_matches(parts: list):
    for i in range(len(parts[0])):
        test_l = [item[i] for item in parts]
        if False == single_char_or_wild(test_l):
            return False
    return True


def smallest_pattern(in_s: str) -> int:
    in_len = len(in_s)
    test_s = in_s + in_len * '?'

    for i in range(1, in_len):
        ovf_len = math.ceil(in_len / i) * i
        parts = [test_s[0 + idx: i + idx] for idx in range(0, ovf_len, i)]
        if True == list_members_are_matches(parts):
          return i
    return in_len

def sum_barcodes(filename: str, msg: str):
    total = 0
    for row in load_input(filename):
        total += smallest_pattern(row)
    print(msg, total)

def sum_all_lines(filename: str, msg:str):
    in_data = load_input(filename)
    cat_s = ''.join(in_data)
    print(msg, smallest_pattern(cat_s))


sum_barcodes('test_input.txt', "Test patterns total:")
sum_barcodes('puzzle_input.txt', "Puzzle paterns total:")
sum_all_lines('test_input2.txt', "Long Test Barcode:")
sum_all_lines('puzzle_input.txt', "Long Puzzle Barcode:")
