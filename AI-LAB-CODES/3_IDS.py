# Program 3: 8-Puzzle Problem Using Iterative Deepening Search (IDS)

start = (1, 2, 3,
         0, 4, 6,
         7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


def moves(s):
    b = s.index(0)
    out = []

    for d in (-3, 3, -1, 1):
        n = b + d

        if n < 0 or n > 8:
            continue

        if d == -1 and b % 3 == 0:
            continue

        if d == 1 and b % 3 == 2:
            continue

        t = list(s)
        t[b], t[n] = t[n], t[b]
        out.append(tuple(t))

    return out


def show(s):
    for i in (0, 3, 6):
        print(s[i:i + 3])
    print()


def dls(s, limit, path):
    if s == goal:
        return path

    if limit == 0:
        return None

    for n in moves(s):
        if n not in path:
            r = dls(n, limit - 1, path + [n])

            if r:
                return r

    return None


def ids():
    for depth in range(50):
        r = dls(start, depth, [start])

        if r:
            return r

    return None


ids_solution = ids()

if ids_solution:
    print("IDS moves:", len(ids_solution) - 1)
    print("\nIDS Solution:")

    for s in ids_solution:
        show(s)
else:
    print("No solution found within the depth limit.")
