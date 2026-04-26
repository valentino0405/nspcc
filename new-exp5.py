class Quad:
    def __init__(self, op, a1, a2, res):
        self.op = op
        self.a1 = a1
        self.a2 = a2
        self.res = res


class Triple:
    def __init__(self, op, a1, a2):
        self.op = op
        self.a1 = a1
        self.a2 = a2


def get_code():
    choice = int(input("1. Enter in code\n2. Read from input.txt\nEnter choice: "))

    if choice == 1:
        return [
            "f = c + d",
            "e = a - f",
            "g = b * e"
        ]
    else:
        with open("input.txt", "r") as file:
            return [line.strip() for line in file if line.strip()]


code = get_code()

quads = []
triples = []

for line in code:
    parts = line.split()

    res = parts[0]
    a1 = parts[2]
    op = parts[3]
    a2 = parts[4]

    quads.append(Quad(op, a1, a2, res))
    triples.append(Triple(op, a1, a2))

print("\nQuadruples")
print("Op   Arg1 Arg2 Result")
for q in quads:
    print(f"{q.op:<4} {q.a1:<4} {q.a2:<4} {q.res:<4}")

print("\nTriples")
print("No   Op   Arg1 Arg2")
for i in range(len(triples)):
    t = triples[i]
    print(f"{i:<4} {t.op:<4} {t.a1:<4} {t.a2:<4}")