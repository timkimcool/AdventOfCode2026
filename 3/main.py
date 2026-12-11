def part1():
    with open("input.txt", "r") as file:
        # create number grid
        grid = []
        for l in file:
            new_set = set()
            for i, val in enumerate(l.strip()):
                if val == "#":
                    new_set.add(i)
            grid.append(new_set)

        # count squares
        count = 0
        for y1, row in enumerate(grid):
            arr = sorted(row)
            for x1 in range(len(arr)):
                for x2 in range(x1 + 1, len(arr)):
                    distance = arr[x2] - arr[x1]
                    y2 = y1 + distance
                    if y2 < len(grid) and arr[x1] in grid[y2] and arr[x2] in grid[y2]:
                        count += 1
        return count


def part2():
    with open("input.txt", "r") as file:
        # create number grid
        grid = []
        for l in file:
            new_set = set()
            for i, val in enumerate(l.strip()):
                if val == "#":
                    new_set.add(i)
            grid.append(new_set)

        # count squares
        count = 0
        for y1, row in enumerate(grid):
            for x1 in row:
                count += count_squares_for_point(grid, y1, x1)
        return count


def count_squares_for_point(grid, y1, x1) -> int:
    # first # is given
    count = 0
    for y2 in range(y1, len(grid)):
        for x2 in grid[y2]:
            if x2 <= x1:
                continue

            # dis between corner 1 and corner 2
            xdis = x2 - x1
            ydis = y2 - y1

            # corner 3
            x3 = x2 - ydis
            y3 = y2 + xdis

            # corner 4
            x4 = x1 - ydis
            y4 = y1 + xdis

            if not (0 <= y3 < len(grid) and 0 <= y4 < len(grid)):
                continue

            if x3 in grid[y3] and x4 in grid[y4]:
                count += 1
    return count


if __name__ == "__main__":
    print("answer part 1: ", part1())
    print("answer part 2: ", part2())
