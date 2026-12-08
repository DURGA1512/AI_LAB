# Program 8: Propositional Logic - Resolution Algorithm

clauses = [
    [
        (True, "food", ("x",)),
        (False, "likes", ("John", "x"))
    ],
    [
        (True, "eats", ("y", "z")),
        (False, "killed", ("y",)),
        (False, "food", ("z",))
    ],
    [
        (False, "eats", ("Anil", "Peanuts"))
    ],
    [
        (False, "alive", ("Anil",))
    ],
    [
        (True, "alive", ("x",)),
        (True, "killed", ("x",))
    ],
    [
        (True, "likes", ("John", "Peanuts"))
    ]
]

count = 0


def is_variable(x):
    return isinstance(x, str) and x.islower()


def apply(x, subs):
    while is_variable(x) and x in subs:
        x = subs[x]
    return x


def unify(x, y, subs):
    x = apply(x, subs)
    y = apply(y, subs)

    if x == y:
        return True

    if is_variable(x):
        subs[x] = y
        return True

    if is_variable(y):
        subs[y] = x
        return True

    return False


def resolve(c1, c2):
    global count
    count += 1

    new_clause = []

    # Standardize variables in the second clause apart.
    for neg, pred, args in c2:
        args = tuple(
            a + str(count) if is_variable(a) else a
            for a in args
        )
        new_clause.append((neg, pred, args))

    c2 = new_clause
    resolvents = []

    for l1 in c1:
        for l2 in c2:
            if l1[0] == l2[0] or l1[1] != l2[1]:
                continue

            if len(l1[2]) != len(l2[2]):
                continue

            subs = {}
            success = True

            for a, b in zip(l1[2], l2[2]):
                if not unify(a, b, subs):
                    success = False
                    break

            if success:
                result = []

                for lit in c1:
                    if lit != l1:
                        result.append((
                            lit[0],
                            lit[1],
                            tuple(apply(a, subs) for a in lit[2])
                        ))

                for lit in c2:
                    if lit != l2:
                        result.append((
                            lit[0],
                            lit[1],
                            tuple(apply(a, subs) for a in lit[2])
                        ))

                if result not in resolvents:
                    resolvents.append(result)

    return resolvents


def resolution():
    known = list(clauses)

    while True:
        new = []

        for i in range(len(known)):
            for j in range(i + 1, len(known)):
                results = resolve(known[i], known[j])

                for clause in results:
                    if not clause:
                        print("Empty clause obtained!")
                        print("Contradiction found.")
                        print("John likes peanuts: PROVED")
                        return

                    if clause not in known and clause not in new:
                        new.append(clause)

        if not new:
            print("No contradiction found.")
            return

        known.extend(new)


resolution()
