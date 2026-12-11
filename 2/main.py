from collections import Counter


def part1():
    ins = "roygbv"
    index_map = {val: i for i, val in enumerate(ins)}
    count = 0
    cur_letter = "r"

    with open("input.txt", "r") as file:
        dir = file.readline().strip()
        for l in dir:
            count += calculateDistance(index_map, cur_letter, l)
            cur_letter = l
        return count


def calculateDistance(index_map, start, end):
    d = index_map[end] - index_map[start]
    return d if d > 0 else d + len(index_map)


def part2():
    with open("input.txt", "r") as file:
        counter = Counter(file.readline().strip())
        count = 0
        ins = "roygbv"
        for l in ins:
            count += 6 * counter[l] - 1
        return count + 1


if __name__ == "__main__":
    print("answer part 1: ", part1())
    print("answer part 2: ", part2())
