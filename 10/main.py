import time
from collections import deque


def part1():
    counts = []
    with open("input.txt", "r") as file:
        grid = []
        for line in file:
            row = line.strip()
            if not row:
                counts.append(process(grid))
                grid = []
            else:
                grid.append(list(row))
        counts.append(process(grid))
        total = 1
        for val in counts:
            total *= val
        return total


def process(grid):
    targets = []
    total = 0
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "@":
                targets.append((x, y))
    for (
        x,
        y,
    ) in targets:
        stack = [(x, y)]
        visited = {(x, y)}
        tmp_stack = []
        count = 1
        while stack:
            x1, y1 = stack.pop()

            moves = getNextMoves(x1, y1, grid, visited)
            if moves and moves[0] == "DONE":
                break
            elif moves:
                tmp_stack.extend(moves)

            if not stack:
                count += 1
                if tmp_stack:
                    stack = tmp_stack
                    tmp_stack = []
        total += count
    return total


def getNextMoves(x, y, grid, visited):
    moves = []
    coord = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for dx, dy in coord:
        x1, y1 = dx + x, dy + y
        if grid[y1][x1] == "S":
            return ["DONE"]
        elif grid[y1][x1] == "." and (x1, y1) not in visited:
            moves.append((x1, y1))
            visited.add((x1, y1))
    return moves


def part2():
    counts = []
    with open("input.txt", "r") as file:
        grid = []
        for line in file:
            row = line.strip()
            if not row:
                counts.append(process2(grid))
                grid = []
            else:
                grid.append(list(row))
        counts.append(process2(grid))
        total = 1
        for val in counts:
            total *= val
        return total


def process2(grid):
    targets = []
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x] == "@":
                targets.append((x, y))

    stack = [targets]
    visited = {frozenset(targets)}
    tmp_stack = []
    count = 0
    while stack:
        print(len(stack))
        targets = stack.pop()

        if checkComplete(targets, grid):
            return count

        moves = getNextMoves2(targets, grid, visited)
        tmp_stack.extend(moves)

        if not stack:
            count += 1
            stack = tmp_stack
            tmp_stack = []


def checkComplete(targets, grid):
    done = True
    for x, y in targets:
        if grid[y][x] != "S":
            return False
    return done


def getNextMoves2(targets, grid, visited):
    moves = []
    coord = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    for dx, dy in coord:
        new_target = []
        for x, y in targets:
            x1, y1 = dx + x, dy + y
            if grid[y1][x1] in (".", "S", "@"):
                new_target.append((x1, y1))
            else:
                new_target.append((x, y))
        state = frozenset(new_target)

        if state not in visited:
            visited.add(state)
            moves.append(new_target)
    return moves


if __name__ == "__main__":
    start = time.perf_counter()
    ans = part1()
    end = time.perf_counter()
    print("answer part 1:", ans, f"({end - start:.4f} seconds)")

    start = time.perf_counter()
    ans = part2()
    end = time.perf_counter()
    print("answer part 2:", ans, f"({end - start:.4f} seconds)")
