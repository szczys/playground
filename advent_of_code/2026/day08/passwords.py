class Password:
    def __init__(self, seed: str, start: int, length: int):
        self.seed = seed
        self.start = start
        self.length = length

    def get_idx_limit(self, seed_len: int, start:int, pw_len: int):
        x = seed_len
        idx = 0

        while x < start + pw_len:
            idx += 1
            x += idx

        return idx

    def get_gen_idx(self, seed_len: int, idx: int):
        return sum(range(idx + 1)) + seed_len - idx

    def get_password(self, seed: int, st: int, l: int):
        p = seed
        idx = 0

        idx_limit = self.get_idx_limit(len(seed), st, l)

        # Generate minimum string
        while len(p) < idx_limit + idx_limit:
            gen = p[idx:idx+idx+1][::-1]
            p += gen
            idx += 1

        # Calculate start idx
        target_idx = st - 1 # strings are zero indexed
        start_idx = idx_limit
        while self.get_gen_idx(len(seed), start_idx) > target_idx:
            start_idx -= 1

        # Generate the tail of the password
        gen_tail = ''
        for i in range(start_idx - 1, idx_limit):
            gen_tail += p[i:i+i+1][::-1]

        # Slice the actual password from the tail
        tail_idx = target_idx - self.get_gen_idx(len(seed), start_idx)
        return gen_tail[tail_idx: tail_idx + l]

    def process(self):
        return self.get_password(self.seed, self.start, self.length)

    def process_large(self, offset: int):
        return self.get_password(self.seed, self.start + offset, self.length)

p = Password("abcde", 60, 8)
print("Password (test):", p.process())
print("Password long (test):", p.process_large(100000000000000))


q = Password("nbwqgjfk", 1309, 16)
print("Password (puzzle):", q.process())
print("Password long (puzzle):", q.process_large(100000000000000))
