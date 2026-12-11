from collections import Counter


def part1():
    with open("input.txt", "r") as file:
        nums = list(map(int, file.read().split()))
        count = Counter(nums)
        ans = 1
        for num, _ in count.most_common(3):
            ans *= num
        return ans

def part2():
    with open("input.txt", "r") as file:
        nums = list(map(int, file.read().split()))
        count = Counter(nums)
        ans = 1
        for num, _ in count.most_common()[:-4:-1]:
            ans *= num
        return ans

if __name__ == "__main__":
    print("answer part 1: ", part1())
    print("answer part 2: ", part2())
