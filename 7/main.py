import time
from collections import defaultdict


def part1():
    loc_map = {
        "is at": {},
        "between": defaultdict(list),
        "relative": defaultdict(list),
        "side": defaultdict(list),
    }
    with open("input.txt", "r") as file:
        for line in file:
            line = line.strip()
            processLine(line, loc_map)
        stack = {"SHOVEL"}
        while "SHOVEL" not in loc_map["is at"]:
            if not stack:
                stack = {"SHOVEL"}
            else:
                key = stack.pop()
                processKey(key, stack, loc_map)
        x, y = loc_map["is at"]["SHOVEL"]
        return str(int(x)) + "," + str(int(y))


def processLine(line, loc_map):
    loc = line.split(" ")
    if "is at" in line:
        x, y = loc[-1].split(",")
        loc_map["is at"][loc[0]] = (int(x), int(y))
    elif "between" in line:
        loc_map["between"][loc[0]].append((loc[3], loc[5]))
        loc_map["side"][loc[3]].append((loc[0], loc[5]))
        loc_map["side"][loc[5]].append((loc[0], loc[3]))
    else:
        x, y = loc[2].split(",")
        loc_map["relative"][loc[0]].append((int(x), int(y), loc[-1]))
        loc_map["relative"][loc[-1]].append((int(x) * -1, int(y) * -1, loc[0]))


def processKey(key, stack, loc_map):
    if key in loc_map["is at"]:
        return

    if key in loc_map["relative"]:
        for val in loc_map["relative"][key]:
            x, y, key1 = val
            if key1 in loc_map["is at"]:
                x1, y1 = loc_map["is at"][key1]
                loc_map["is at"][key] = (x + x1, y1 + y)
                del loc_map["relative"][key]
                break
            elif key not in stack:
                stack.add(key1)

    if key in loc_map["side"]:
        for val in loc_map["side"][key]:
            a, b = val
            if a in loc_map["is at"] and b in loc_map["is at"]:
                x1, y1 = loc_map["is at"][a]
                x2, y2 = loc_map["is at"][b]
                loc_map["is at"][key] = (x1 * 2 - x2, y1 * 2 - y2)
                del loc_map["side"][key]
                break
            else:
                if a not in loc_map["is at"]:
                    stack.add(a)
                if b not in loc_map["is at"]:
                    stack.add(b)

    if key in loc_map["between"]:
        for val in loc_map["between"][key]:
            a, b = val
            if a in loc_map["is at"] and b in loc_map["is at"]:
                x1, y1 = loc_map["is at"][a]
                x2, y2 = loc_map["is at"][b]
                loc_map["is at"][key] = ((x1 + x2) / 2, (y1 + y2) / 2)
                del loc_map["between"][key]
            if a not in loc_map["is at"]:
                stack.add(a)
            if b not in loc_map["is at"]:
                stack.add(b)


# find values on reverse logic; add all 3
def part2():
    loc_map = {
        "is at": {},
        "between": defaultdict(list),
        "relative": defaultdict(list),
        "side": defaultdict(list),
    }
    with open("input.txt", "r") as file:
        for line in file:
            line = line.strip()
            processLine(line, loc_map)

        changed = True
        while changed:
            changed = False
            for key in list(loc_map["relative"]):
                if initial_process(key, loc_map):
                    changed = True
            for key in list(loc_map["side"]):
                if initial_process(key, loc_map):
                    changed = True
            for key in list(loc_map["between"]):
                if initial_process(key, loc_map):
                    changed = True
            print(
                len(loc_map["relative"]),
                len(loc_map["side"]),
                len(loc_map["between"]),
                len(loc_map["is at"]),
            )
        x, y = loc_map["is at"]["X"]
        return str(int(x)) + "," + str(int(y))


def initial_process(key, loc_map):
    if key in loc_map["is at"]:
        if key in loc_map["relative"]:
            del loc_map["relative"][key]
        if key in loc_map["side"]:
            del loc_map["side"][key]
        if key in loc_map["between"]:
            del loc_map["between"][key]
        return False

    if key in loc_map["relative"]:
        for val in loc_map["relative"][key]:
            x, y, key1 = val
            if key1 in loc_map["is at"]:
                x1, y1 = loc_map["is at"][key1]
                loc_map["is at"][key] = (x + x1, y1 + y)
                del loc_map["relative"][key]
                return True

    if key in loc_map["side"]:
        for val in loc_map["side"][key]:
            a, b = val
            if a in loc_map["is at"] and b in loc_map["is at"]:
                x1, y1 = loc_map["is at"][a]
                x2, y2 = loc_map["is at"][b]
                loc_map["is at"][key] = (x1 * 2 - x2, y1 * 2 - y2)
                del loc_map["side"][key]
                return True

    if key in loc_map["between"]:
        for val in loc_map["between"][key]:
            a, b = val
            if a in loc_map["is at"] and b in loc_map["is at"]:
                x1, y1 = loc_map["is at"][a]
                x2, y2 = loc_map["is at"][b]
                loc_map["is at"][key] = ((x1 + x2) / 2, (y1 + y2) / 2)
                del loc_map["between"][key]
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

# extend the rules
# -If a location is at specific coordinates, well then we know the coordinates.
# -If we know a location A's dx/dy to another location B with known coordinates, then we can work out the coordinates for A.
# -If we know location M is in the middle of A, B, and we know coordinates for two of those three locations, then we can work out the coordinates for the the third location.
# -Sometimes we find M1 is between A and B but also M2 is between A and B. Well, the coordinates for M1 and M2 are the same.
# -Similarly, sometimes we find M is between A1 and B and M is also between A2 and B. Once more we can conclude that the coordinates for A1 and A2 are the same.
# - There are cases where M1 is between A1 and B1, coordinates for M1 are known but not necessarily for A1 and B1. Another rules state that A1 is dx1/dy1 from A2 and B1 is dx2/dy2 from B2.
# If dx1==dx2 and dy1==dy2 and there is a rule that states M2 is between A2 and B2, then M1 is dx1/dy1 from M2. Think of it as a parallelogram.
# The coordinates for A1, A2, B1 and B2 don't have to be known, we can work out the coordinates for M2 from M1 because the vector from A1 to A2 is the same as the vector from B1 to B2 which is the same as the vector from M1 to M2.
