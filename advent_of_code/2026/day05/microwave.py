import sys
from functools import partial

sys.setrecursionlimit(10000)


def load_input(filename):
    with open(filename, 'r') as f:
        return f.read().strip()


class Buttons:
    def __init__(self, buttons_s: str, depth_limit: int = -1):
        self.buttons = []
        self.parse_buttons(buttons_s)
        self.depth_limit = depth_limit

    def get_button_function(self, btn_s: str):
        if btn_s == '[oct]':
            return partial(self.oct)
        if btn_s == '[bksp]':
            return partial(self.shift_r)

        b = btn_s.strip('[]')

        if b[0] == '*':
            return partial(self.prod, int(b[1:]))
        if b[0] == '/':
            return partial(self.div, int(b[1:]))
        if '->' in b:
            vals = [int(x) for x in b.split('->')]
            return partial(self.substitute, vals[0], vals[1])
        return partial(self.shift_l, int(b))

    def parse_buttons(self, buttons_s: str):
        self.btn_func_l = []
        for b in buttons_s.split(' '):
            self.buttons.append(self.get_button_function(b))

    def shift_l(self, val, disp_val: int):
        if disp_val >= 1000:
            return disp_val
        shift_s = str(disp_val) + str(val)
        return int(shift_s.lstrip('0'))

    def shift_r(self, disp_val: int):
        sft_val = str(disp_val)[:-1]
        return int(sft_val) if sft_val != '' else 0

    def prod(self, val, disp_val: int):
        prod = disp_val * val
        if prod < 10000:
            return prod
        return disp_val


    def div(self, val, disp_val: int):
        if int(disp_val / val) > 9999:
            print(disp_val, val)

        return int(disp_val / val)

    def substitute(self, a, b, disp_val: int):
        sub_s = str(disp_val)
        sub_l = [x if x != str(a) else str(b) for x in sub_s]
        sub_i = int(''.join(sub_l))
        if sub_i < 10000:
            return sub_i
        return disp_val

    def oct(self, disp_val: int):
        new_val = int(oct(disp_val)[2:])
        if new_val < 10000:
            return new_val
        return disp_val

def recurse_buttons(solutions: list, buttons: Buttons, disp_val: int, depth: int = 1):
    if buttons.depth_limit > 0 and depth > buttons.depth_limit:
        return 0

    for i in range(len(buttons.buttons)):
        new_val = buttons.buttons[i](disp_val)

        if new_val not in solutions:
            solutions.append(new_val)

        elif buttons.depth_limit < 0:
            # When buttons are unlimited we can prune values already recorded
            continue

        recurse_buttons(solutions, buttons, new_val, depth + 1)


def sum_combinations_of_n_buttons(filename: str, button_limit: int) -> int:
    '''
    Puzzle 2 flow
    1. store 0
    2a. Check if we are bounded and stop if bounding reached
    2b. Create one instance for each button with input display value
    3. press one button for each instance
    4. If the value is a new one, record it
    5a. If number of button presses is unbounded, we can stop here
    5b. If number of button presses is bounded, we need to keep going until limit is reached.
    6. go to 2 with each new value
    '''

    b = Buttons(load_input(filename), button_limit)
    solutions = [0]
    recurse_buttons(solutions, b, 0)
    return sum(solutions)


print("3-button limit (test):", sum_combinations_of_n_buttons('test_input.txt', 3))
print("3-button limit (puzzle):", sum_combinations_of_n_buttons('puzzle_input.txt', 3))
print("No button limit (test):", sum_combinations_of_n_buttons('test_input.txt', -1))
print("No button limit (puzzle):", sum_combinations_of_n_buttons('puzzle_input.txt', -1))
