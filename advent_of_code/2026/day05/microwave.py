from functools import partial
from itertools import product

def load_input(filename):
    with open(filename, 'r') as f:
        return f.read().strip()


class Microwave:
    def __init__(self, buttons_s: str):
        self.display_reset()
        self.buttons = buttons_s
        self.parse_buttons(self.buttons)

    def __str__(self):
        return str(self.display)

    def display_reset(self):
        self.display = 0

    def run_iterations(self, num, debug=False):
        perms = []
        for i in range(1, num + 1):
            perms += list(product(range(len(self.btn_func_l)), repeat=i))

        solutions = {}
        for p in perms:
            self.display_reset()
            for i in p:
                self.btn_func_l[i]()
            if self.display not in solutions:
                solutions[self.display] = p
        if debug:
            for i in sorted(solutions):
                print(i, solutions[i])
        print("Total:", sum(solutions))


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
            self.btn_func_l.append(self.get_button_function(b))


    def shift_l(self, val):
        shift_s = str(self.display) + str(val)
        self.display = int(shift_s.lstrip('0'))

    def shift_r(self):
        sft_val = str(self.display)[:-1]
        self.display = int(sft_val) if sft_val != '' else 0

    def prod(self, val):
        self.display *= val

    def div(self, val):
        self.display = int(self.display / val)

    def substitute(self, a, b):
        sub_s = str(self.display)
        sub_l = [x if x != str(a) else str(b) for x in sub_s]
        self.display = int(''.join(sub_l))

    def oct(self):
        self.display = int(oct(self.display)[2:])



t = Microwave(load_input('test_input.txt'))
t.run_iterations(3)

p = Microwave(load_input('puzzle_input.txt'))
p.run_iterations(3)

