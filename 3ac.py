def prec(c):
    if c == '+' or c == '-':
        return 1
    if c == '*' or c == '/':
        return 2
    return 0


temp = 1


def process(values, ops):
    global temp

    b = values.pop()
    a = values.pop()
    op = ops.pop()

    tempVar = "t" + str(temp)
    temp += 1

    print(f"{tempVar} = {a} {op} {b}")
    values.append(tempVar)


def main():
    exp = input("Enter expression (example x=(a+b)*(c-d)): ").replace(" ", "")

    lhs = exp[0]
    rhs = exp[2:]

    values = []
    ops = []

    for c in rhs:

        if c.isalnum():
            values.append(c)

        elif c == '(':
            ops.append(c)

        elif c == ')':
            while ops[-1] != '(':
                process(values, ops)
            ops.pop()

        elif c in "+-*/":
            while len(ops) > 0 and prec(ops[-1]) >= prec(c):
                process(values, ops)
            ops.append(c)

    while len(ops) > 0:
        process(values, ops)

    print(f"{lhs} = {values.pop()}")


if __name__ == "__main__":
    main()