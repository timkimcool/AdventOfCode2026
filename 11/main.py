import time
# A*

def part1():
    acc = 2026
    with open("input.txt", "r") as file:
        for line in file:
            ins = line.strip().split(" ")
            print(ins)
            do = True
            if len(ins) > 5:
                if ins[7] == "<" and not (acc < int(ins[-1])):
                    do = False
                elif ins[7] == ">" and not (acc > int(ins[-1])):
                    do = False
            if do:
                try:
                    val = int(ins[4])
                    if ins[3] == "+":
                        acc += val
                    elif ins[3] == "-":
                        acc -= val
                except:
                    val = int(ins[2])
                    if ins[3] == "+":
                        acc += val
                    elif ins[3] == "-":
                        acc = val - acc

    return acc


def part2():
    with open("input.txt", "r") as file:

        return


if __name__ == "__main__":
    start = time.perf_counter()
    ans = part1()
    end = time.perf_counter()
    print("answer part 1:", ans, f"({end - start:.4f} seconds)")

    start = time.perf_counter()
    ans = part2()
    end = time.perf_counter()
    print("answer part 2:", ans, f"({end - start:.4f} seconds)")
