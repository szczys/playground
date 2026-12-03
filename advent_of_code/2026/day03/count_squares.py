'''
1. list of rows containing the index of each tree
2. iterate rows to test top-left of each square
'''

def load_input(filename: str, tree_c: chr) -> list:
    with open(filename, 'r') as f:
        in_data = f.read().splitlines()
    rows = []
    for r in in_data:
        cols = []
        for i,c in enumerate(r):
            if c == tree_c:
                cols.append(i)
        rows.append(cols)

    return rows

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

def count_tree_map(filename: str, Expected=-1):
    map_l = load_input(filename, '#')
    count = count_squares(map_l)

    pass_fail = ""
    if Expected >= 0:
        if Expected == count:
            pass_fail = "(pass)"
        else:
            pass_fail = "(fail)"
    print("Squares:", count, pass_fail)

count_tree_map('test_input01.txt', 1)
count_tree_map('test_input02.txt', 1)
count_tree_map('test_input03.txt', 1)
count_tree_map('test_input04.txt', 1)
count_tree_map('test_input05.txt', 2)
count_tree_map('test_input06.txt', 2)
count_tree_map('test_input07.txt', 2)
count_tree_map('test_input08.txt', 2)
count_tree_map('test_input09.txt', 5)
count_tree_map('test_input10.txt', 30)

print()
print('############################')
print()

count_tree_map('puzzle_input.txt')
