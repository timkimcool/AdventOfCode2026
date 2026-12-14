import time


def part1():
    grid = []
    with open("input.txt", "r") as file:
        for line in file:
            grid.append(list(line.strip()))
    changed = True
    while changed:
        changed = process(grid)
    return getCost(grid)


def process(grid):
    changed = False

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "#":
                continue

            choices = getChoices(grid, x, y)

            if grid[y][x] == ".":
                if not choices:
                    return None

                if len(choices) == 1:
                    grid[y][x] = choices[0]
                    changed = True

            elif grid[y][x] not in choices:
                return None

    return changed


def getCost(grid):
    base_cost = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] in base_cost:
                total += base_cost[grid[y][x]] * (1 + 1 * y + 1000 * x)
    return total


def part2():
    with open("input.txt", "r") as file:
        grid = [list(line.strip()) for line in file]

    total_pieces = countPieces(grid)
    grid = solve(grid, total_pieces)
    return getCost(grid)


def solve(grid, total_pieces):
    while True:
        changed = process(grid)
        if changed is None:
            return None
        if not changed:
            break

    if cycleExists(grid, total_pieces):
        return None

    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != ".":
                continue

            for val in getChoices(grid, x, y):
                new_grid = [row[:] for row in grid]
                new_grid[y][x] = val

                result = solve(new_grid, total_pieces)

                if result is not None:
                    return result

            return None
    return grid


def getChoices(grid, x, y):
    coord = [
        (0, 1, ("L", "J", "|"), "S"),
        (0, -1, ("F", "7", "|"), "N"),
        (1, 0, ("7", "J", "-"), "E"),
        (-1, 0, ("F", "L", "-"), "W"),
    ]

    side_map = {
        "SE": "F",
        "SW": "7",
        "NE": "L",
        "NW": "J",
        "SN": "|",
        "EW": "-",
    }

    required = set()
    available = set()

    for dx, dy, pipes, direction in coord:
        x2, y2 = x + dx, y + dy

        if not (0 <= x2 < len(grid[0]) and 0 <= y2 < len(grid)):
            continue

        neighbor = grid[y2][x2]

        if neighbor in pipes:
            required.add(direction)
            available.add(direction)

        elif neighbor == ".":
            available.add(direction)

    choices = []

    for sides, val in side_map.items():
        if required <= set(sides) <= available:
            choices.append(val)

    return choices


def countPieces(grid):
    count = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] != "#":
                count += 1
    return count


def cycleExists(grid, count):
    seen = set()
    coord = {
        "F": [(0, 1), (1, 0)],
        "7": [(0, 1), (-1, 0)],
        "L": [(0, -1), (1, 0)],
        "J": [(0, -1), (-1, 0)],
        "|": [(0, 1), (0, -1)],
        "-": [(1, 0), (-1, 0)],
    }

    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if grid[y][x] == "." or grid[y][x] == "#" or (x, y) in seen:
                continue
            has_cycle = False
            visited = set()
            stack: list[tuple[int, int, tuple[int, int] | None]] = [(x, y, None)]
            while stack:
                x1, y1, parent = stack.pop()
                if (x1, y1) in visited:
                    has_cycle = True
                    continue
                visited.add((x1, y1))
                seen.add((x1, y1))
                for dx, dy in coord[grid[y1][x1]]:
                    x2, y2 = x1 + dx, y1 + dy
                    if not (0 <= x2 < len(grid[0]) and 0 <= y2 < len(grid)):
                        continue

                    if (x2, y2) == parent:
                        continue

                    val = grid[y2][x2]

                    if val not in coord:
                        continue

                    if (-dx, -dy) not in coord[val]:
                        continue

                    if (x2, y2) in visited:
                        has_cycle = True
                    else:
                        stack.append((x2, y2, (x1, y1)))

            if has_cycle and len(visited) < count:
                return True
    return False


if __name__ == "__main__":
    start = time.perf_counter()
    ans = part1()
    end = time.perf_counter()
    print("answer part 1:", ans, f"({end - start:.4f} seconds)")

    start = time.perf_counter()
    ans = part2()
    end = time.perf_counter()
    print("answer part 2:", ans, f"({end - start:.4f} seconds)")

    # profiler: python3 -m cProfile -s cumulative day9.py
