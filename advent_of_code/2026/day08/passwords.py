class Password:
    def __init__(self, seed: str, start: int, length: int):
        self.seed = seed
        self.start = start
        self.length = length

    def process(self):
        p = self.seed
        idx = 0

        while len(p) < self.start + self.length:
            p += p[idx:idx+idx+1][::-1]
            idx += 1

        return p[self.start - 1: self.start + self.length - 1]


p = Password("abcde", 60, 8)
print("Password (test):", p.process())

q = Password("nbwqgjfk", 1309, 16)
print("Password (puzzle):", q.process())

