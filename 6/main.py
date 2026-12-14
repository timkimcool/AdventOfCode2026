import time
from collections import defaultdict


def part1():
    # create graph
    graph = defaultdict(set)
    with open("input.txt", "r") as file:
        for line in file:
            line = line.strip()
            key = line[0 : line.index("-")]
            vals = line[line.index("-") + 1 :].split(",")
            graph[key] = graph[key] | set(vals)
            for val in vals:
                graph[val].add(key)
    # get to middle
    nodes = set(graph.keys())
    seen = set()
    while len(nodes) > 2:
        if not seen:
            for key in nodes.copy():
                if len(graph[key]) < 4:
                    nodes.remove(key)
                    seen.add(key)
        else:
            for key in seen.copy():
                for val in graph[key]:
                    if val not in seen:
                        nodes.remove(val)
                        seen.add(val)
    return nodes.pop()


def part2():
    # create graph
    graph = defaultdict(set)
    with open("input.txt", "r") as file:
        i = 0
        for line in file:
            line = line.strip()
            key = line[0 : line.index("-")]
            vals = line[line.index("-") + 1 :].split(",")
            graph[key] = graph[key] | set(vals)
            for val in vals:
                graph[val].add(key)
            i += 1

    # make outer box
    corners = []
    for key in graph:
        if len(graph[key]) == 2:
            corners.append(key)
    for corner in corners:
        for first in [True, False]:
            grid = []m
            seen = set()
            createOuterLayer(grid, graph, seen, corner, corners, first)
            fillGrid(grid, graph, seen)
            x1, y1 = 0, 0
            for y in range(len(grid)):
                for x in range(len(grid[y])):
                    if grid[y][x] == "1":
                        x1, y1 = 47 - x, 30 - y
            try:
                if grid[59 - y1][29 - x1] == "2" and grid[35 - y1][56 - x1] == "3":
                    for y in range(len(grid)):
                        for x in range(len(grid[y])):
                            if grid[y][x] == "2026":
                                return (x + x1, y + y1)
            except Exception:
                continue
    return


def getNode(graph, val, seen):
    for node in graph[val]:
        if len(graph[node]) <= 3 and node not in seen:
            return node
    return 0


def getNodeStart(graph, val, seen, first):
    for node in graph[val]:
        if len(graph[node]) <= 3 and node not in seen and not first:
            first = True
            continue
        if len(graph[node]) <= 3 and node not in seen:
            return node
    return 0


def createOuterLayer(grid, graph, seen, corner, corners, first):
    row = [corner]
    seen.add(corner)
    run = True
    while run:
        val = row[-1]
        node = getNodeStart(graph, val, seen, first)
        if (node in corners and node not in seen) or not node:
            run = False
        if node:
            row.append(node)
        seen.add(node)
    grid.append(row)

    run = True
    i = 0
    while run:
        row = [0] * len(grid[0])
        start = grid[i][0]
        end = grid[i][len(grid[0]) - 1]
        start_node = getNode(graph, start, seen)
        end_node = getNode(graph, end, seen)
        row[0] = start_node
        row[len(row) - 1] = end_node
        seen.add(start_node)
        seen.add(end_node)
        i += 1
        grid.append(row)
        if end_node in corners:
            run = False

    i = 0
    run = True
    while run:
        val = grid[-1][i]
        i += 1
        node = getNode(graph, val, seen)
        if (node in corners and node not in seen) or not node:
            run = False
        if node:
            grid[-1][i] = node
        seen.add(node)


def fillGrid(grid, graph, seen):
    moves = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    for y in range(len(grid) - 1):
        for x in range(len(grid[y])):
            if grid[y][x] != 0:
                continue
            candidates = []
            for x1, y1 in moves:
                val = grid[y + y1][x + x1]
                if val != 0:
                    candidates.append(val)
            if len(candidates) >= 2:
                possible = graph[candidates[0]].copy()

                for candidate in candidates[1:]:
                    possible &= graph[candidate]

                possible -= seen

                if len(possible) == 1:
                    node = possible.pop()
                    grid[y][x] = node
                    seen.add(node)


if __name__ == "__main__":
    start = time.perf_counter()
    print("answer part 1:", part1())
    end = time.perf_counter()
    print(f"Part 1 elapsed: {end - start:.4f} seconds")

    start = time.perf_counter()
    print("answer part 2:", part2())
    end = time.perf_counter()
    print(f"Part 2 elapsed: {end - start:.4f} seconds")
