def imp(f):
    if not isinstance(f, tuple):
        return f
    op = f[0]
    if op == "implies":
        return ("or", ("not", imp(f[1])), imp(f[2]))
    if op in ("and", "or"):
        return (op, imp(f[1]), imp(f[2]))
    if op in ("not", "forall", "exists"):
        return (op, f[1], imp(f[2])) if op != "not" else ("not", imp(f[1]))
    return f


def nnf(f):
    if not isinstance(f, tuple):
        return f
    op = f[0]
    if op == "not":
        x = f[1]
        if x[0] == "not":
            return nnf(x[1])
        if x[0] in ("and", "or"):
            new_op = "or" if x[0] == "and" else "and"
            return (new_op, nnf(("not", x[1])), nnf(("not", x[2])))
        if x[0] in ("forall", "exists"):
            new_op = "exists" if x[0] == "forall" else "forall"
            return (new_op, x[1], nnf(("not", x[2])))
        return f
    if op in ("and", "or"):
        return (op, nnf(f[1]), nnf(f[2]))
    if op in ("forall", "exists"):
        return (op, f[1], nnf(f[2]))
    return f


def replace(f, var, value):
    if not isinstance(f, tuple):
        return value if f == var else f
    if f[0] in ("forall", "exists") and f[1] == var:
        return f
    return tuple(replace(x, var, value) if isinstance(x, tuple) or x == var else x
                 for x in f)


def skolem(f, universals=None, count=None):
    if universals is None:
        universals = []
    if count is None:
        count = [0]
    if not isinstance(f, tuple):
        return f
    op = f[0]
    if op == "forall":
        return skolem(f[2], universals + [f[1]], count)
    if op == "exists":
        count[0] += 1
        name = "SK" + str(count[0])
        if universals:
            name += "(" + ",".join(universals) + ")"
        return skolem(replace(f[2], f[1], name), universals, count)
    if op in ("and", "or"):
        return (op, skolem(f[1], universals, count),
                skolem(f[2], universals, count))
    return f


def cnf(f):
    if not isinstance(f, tuple):
        return f
    op = f[0]
    if op == "forall":
        return cnf(f[2])
    if op == "and":
        return ("and", cnf(f[1]), cnf(f[2]))
    if op == "or":
        a, b = cnf(f[1]), cnf(f[2])
        if isinstance(a, tuple) and a[0] == "and":
            return ("and", cnf(("or", a[1], b)), cnf(("or", a[2], b)))
        if isinstance(b, tuple) and b[0] == "and":
            return ("and", cnf(("or", a, b[1])), cnf(("or", a, b[2])))
        return ("or", a, b)
    return f


def show(f):
    if not isinstance(f, tuple):
        return str(f)
    op = f[0]
    if op == "atom":
        return f[1] + "(" + ",".join(f[2:]) + ")"
    if op == "not":
        return "¬" + show(f[1])
    if op in ("and", "or"):
        symbol = " ∧ " if op == "and" else " ∨ "
        return "(" + show(f[1]) + symbol + show(f[2]) + ")"
    if op in ("forall", "exists"):
        symbol = "∀" if op == "forall" else "∃"
        return symbol + f[1] + " " + show(f[2])
    return str(f)


formula = (
    "and",
    ("forall", "x",
     ("implies", ("atom", "Human", "x"), ("atom", "Mortal", "x"))),
    ("exists", "y", ("atom", "Human", "y"))
)

result = cnf(skolem(nnf(imp(formula))))

print("Original:", show(formula))
print("CNF:", show(result))
