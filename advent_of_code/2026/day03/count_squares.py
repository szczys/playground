'''
1. list of rows containing the index of each tree
2. iterate rows to test top-left of each square
'''

def load_input(filename: str, tree_c: chr):
    with open(filename, 'r') as f:
        in_data = f.read().splitlines()
    rows = []
    for r in in_data:
        cols = []
        for i,c in enumerate(r):
            if c == tree_c:
                cols.append(i)
        rows.append(cols)

    return rows, len(in_data[0])

def count_squares(map_l: list):
    count = 0
    row_cnt = len(map_l)

    for top_idx,cols_top in enumerate(map_l):
        tree_cnt = len(cols_top)
        if tree_cnt < 2:
            continue

        # Top left
        for i,c_left in enumerate(cols_top):
            if i == tree_cnt - 1:
                continue

            # Top right
            for right_idx in range(i + 1, tree_cnt):
                c_right = cols_top[right_idx]
                side_len = c_right - c_left

                if top_idx + side_len >= row_cnt:
                    break

                cols_bottom = map_l[top_idx + side_len]

                if c_right in cols_bottom and c_left in cols_bottom:
                    count += 1

    return count

def is_rotated_square(x1: int, y1: int, x2: int, y2: int, map_l: list) -> bool:
    top_x_offset = x2 - x1
    top_y_offset = y2 - y1

    x3 = x1 - top_y_offset
    if x3 < 0:
        return False
    y3 = y1 + top_x_offset
    if y3 >= len(map_l):
        return False

    x4 = x2 - top_y_offset
    if x4 < 0:
        return False
    y4 = y2 + top_x_offset
    if y4 >= len(map_l):
        return False

    if x3 not in map_l[y3]:
        return False
    if x4 not in map_l[y4]:
        return False

    return True

def count_rotated_squares(map_l: list, width: int):
    count = 0

    for top_idx,cols_top in enumerate(map_l):
        # Top left
        for i,c_left in enumerate(cols_top):
            if c_left == width - 1:
                continue

            # range of row offsets
            for test_y in range(top_idx, width):
                for test_x in range(c_left + 1, width):
                    if test_x == c_left and test_y == top_idx:
                        continue
                    if test_x not in map_l[test_y]:
                        continue
                    if is_rotated_square(c_left, top_idx, test_x, test_y, map_l):
                        count += 1

    return count

def count_tree_map(filename: str, rotated: bool, Expected=-1):
    map_l, width = load_input(filename, '#')

    if rotated:
        count = count_rotated_squares(map_l, width)
    else:
        count = count_squares(map_l)

    pass_fail = ""
    if Expected >= 0:
        if Expected == count:
            pass_fail = "(pass)"
        else:
            pass_fail = "(fail)"
    print("Squares:", count, pass_fail)

count_tree_map('test_input01.txt', False, 1)
count_tree_map('test_input02.txt', False, 1)
count_tree_map('test_input03.txt', False, 1)
count_tree_map('test_input04.txt', False, 1)
count_tree_map('test_input05.txt', False, 2)
count_tree_map('test_input06.txt', False, 2)
count_tree_map('test_input07.txt', False, 2)
count_tree_map('test_input08.txt', False, 2)
count_tree_map('test_input09.txt', False, 5)
count_tree_map('test_input10.txt', False, 30)

print()
print('############################')
print()

print("Puzzle 1 count:")
count_tree_map('puzzle_input.txt', False)

print()
print('############################')
print()

count_tree_map('test_input11.txt', True, 1)
count_tree_map('test_input12.txt', True, 1)
count_tree_map('test_input13.txt', True, 1)
count_tree_map('test_input14.txt', True, 1)
count_tree_map('test_input15.txt', True, 6)
count_tree_map('test_input16.txt', True, 6)
count_tree_map('test_input17.txt', True, 5)
count_tree_map('test_input18.txt', True, 196)

print()
print('############################')
print()

count_tree_map('puzzle_input.txt', True)
