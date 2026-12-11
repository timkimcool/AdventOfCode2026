def part1():
    vals = set()
    with open("input.txt", "r") as file:
        ins = file.readline().strip().split(" ")
        getIns(ins, [], vals)
    return sum(vals)


def runIns(val, ins):
    if len(ins) == 3:
        num = ins[1]
        if val == 0:
            return int(num)
        else:
            return int(str(val) + num)
    elif "*" in ins:
        num = ins[2]
        return val * int(num)
    elif "/" in ins:
        num = ins[2]
        return val // int(num)
    elif "->" in ins:
        a = ins[1]
        b = ins[4]
        return int(str(val).replace(a, b))
    elif "oct" in ins:
        return int(format(val, "o"))
    elif "bksp" in ins:
        return 0 if len(str(val)) == 1 else int(str(val)[0 : len(str(val)) - 1])


def getIns(ins, cur, vals):
    if len(cur) == 3:
        vals.add(getVal(cur))
    else:
        for a in ins:
            cur_copy = cur.copy()
            cur_copy.append(a)
            getIns(ins, cur_copy, vals)
    return


def getVal(ins):
    val = 0
    for i in ins:
        val = runIns(val, i)
    return val


def getIns2(ins, cur_val, vals):
    stack = [cur_val]
    vals.add(cur_val)

    while stack:
        cur_val = stack.pop()
        for i in ins:
            val = runIns2(cur_val, i)

            if val not in vals:
                vals.add(val)
                stack.append(val)
    return


def runIns2(val, ins):
    num = 0
    if len(ins) == 3:
        num = ins[1]
        if val == 0:
            num = int(num)
        else:
            num = int(str(val) + num)
    elif "*" in ins:
        num = ins[2]
        num = val * int(num)
    elif "/" in ins:
        num = ins[2]
        num = val // int(num)
    elif "->" in ins:
        a = ins[1]
        b = ins[4]
        num = int(str(val).replace(a, b))
    elif "oct" in ins:
        num = int(format(val, "o"))
    elif "bksp" in ins:
        num = 0 if len(str(val)) == 1 else int(str(val)[0 : len(str(val)) - 1])
    return val if num > 9999 else num


def part2():
    vals = set()
    memo = {}
    with open("input.txt", "r") as file:
        ins = file.readline().strip().split(" ")
        getIns2(ins, 0, vals)
    return sum(vals)


if __name__ == "__main__":
    print("answer part 1: ", part1())
    print("answer part 2: ", part2())
