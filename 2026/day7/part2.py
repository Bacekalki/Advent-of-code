
import re
from z3 import *

points = {}

def get_point(name):
    if name not in points:
        points[name] = (
            Real(f"{name}_x"),
            Real(f"{name}_y")
        )

    return points[name]


def parse_input(solver, filename):
    with open(filename, "r") as file:
        for line_number, line in enumerate(file, 1):
            line = line.strip()

            if not line or line.startswith("```"):
                continue

            
            match = re.fullmatch(
                r"(\w+) is at ([+-]?\d+),([+-]?\d+)",
                line
            )

            if match:
                name, x, y = match.groups()

                px, py = get_point(name)

                solver.add(px == int(x))
                solver.add(py == int(y))
                continue

            
            match = re.fullmatch(
                r"(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)",
                line
            )

            if match:
                name, dx, dy, reference = match.groups()

                px, py = get_point(name)
                rx, ry = get_point(reference)

                solver.add(px == rx + int(dx))
                solver.add(py == ry + int(dy))
                continue

           
            match = re.fullmatch(
                r"(\w+) is between (\w+) and (\w+)",
                line
            )

            if match:
                name, p1, p2 = match.groups()

                px, py = get_point(name)
                x1, y1 = get_point(p1)
                x2, y2 = get_point(p2)

                solver.add(2 * px == x1 + x2)
                solver.add(2 * py == y1 + y2)
                continue


def format_value(value):
    """Print integer coordinates without /1."""
    value = simplify(value)

    if is_rational_value(value):
        if value.denominator_as_long() == 1:
            return str(value.numerator_as_long())

    return str(value)


def solve_for(target):
    solver = Solver()

    parse_input(solver, "input.txt")

    x, y = get_point(target)

    result = solver.check()

    if result == unsat:
        return

    if result == unknown:
        return

    model = solver.model()

    result_x = model.eval(x)
    result_y = model.eval(y)

    print(f"{target}: ({format_value(result_x)}, {format_value(result_y)})")

    solver.add(Or(x != result_x, y != result_y))

    result = solver.check()

if __name__ == "__main__":
    solve_for("X")


# This problem is just solving linear system of equations, so Z3 is used here
