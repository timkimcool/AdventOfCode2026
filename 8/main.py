import time
from math import isqrt


def part1():
    seed, start, length = "", 0, 0
    with open("input.txt", "r") as file:
        file = file.readlines()
        seed = file[0].strip().split(": ")[1]
        start = int(file[1].strip().split(": ")[1])
        length = int(file[2].strip().split(": ")[1])
    pw = seed
    i = 0
    while len(pw) < start + length:
        pw += pw[i : i + i + 1][::-1]
        i += 1
    return pw[start - 1 : start + length - 1]


def part2():
    seed, start, length = "", 0, 0
    with open("input.txt", "r") as file:
        file = file.readlines()
        seed = file[0].strip().split(": ")[1]
        start = int(file[1].strip().split(": ")[1]) + 100000000000000 - 1
        length = int(file[2].strip().split(": ")[1])
    return "".join(get_char(seed, start + i) for i in range(length))


def get_char(seed, pos):
    while pos >= len(seed):
        k = pos - len(seed)

        # Find the step that generated this character
        n = (1 + isqrt(1 + 8 * k)) // 2

        # Find the offset within the appended block
        offset = k - n * (n - 1) // 2

        # Map back to the original character's position
        pos = 2 * n - 2 - offset

    return seed[pos]


if __name__ == "__main__":
    start = time.perf_counter()
    ans = part1()
    end = time.perf_counter()
    print("answer part 1:", ans, f"({end - start:.4f} seconds)")

    start = time.perf_counter()
    ans = part2()
    end = time.perf_counter()
    print("answer part 2:", ans, f"({end - start:.4f} seconds)")
