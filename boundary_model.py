"""Finite exact model of second-edition projection diagnostics."""
from enum import Enum


class Status(Enum):
    DELTA_0 = "interpretation not established"


class Boundary(Enum):
    ONE = "one-sided start zero"
    TWO = "two-sided signed zero"
    O = "ambiguous defined fiber"
    P = "undefined projection"


def partition(universe, projection):
    """Finite partial map represented by dict; returns A, O, P."""
    universe = set(universe)
    if not set(projection) <= universe:
        raise ValueError("Projection domain must be contained in universe")
    fibers = {}
    for u, y in projection.items():
        fibers.setdefault(y, set()).add(u)
    a = {u for u, y in projection.items() if len(fibers[y]) == 1}
    return a, set(projection) - a, universe - set(projection)


def greatest_valid_domain(universe, projection, operations):
    """Greatest subset of singleton fibers closed under all partial operations."""
    a, _, _ = partition(universe, projection)
    ops = tuple(operations)
    s = a.copy()
    while True:
        t = {u for u in a if all(u in op and op[u] in s for op in ops)}
        if t == s:
            return s
        s = t


def factor_query(projection, query):
    """Factor a complete query through the image, or return nonnumeric status."""
    if not set(projection) <= set(query):
        return Status.DELTA_0
    values = {}
    for u, y in projection.items():
        if y in values and values[y] != query[u]:
            return Status.DELTA_0
        values[y] = query[u]
    return values


def demo():
    universe = set("abcdef")
    projection = dict(a=0,b=0,c=1,d=2,e=3)
    operation = dict(c="d",d="c",e="f")
    return partition(universe, projection), greatest_valid_domain(universe,projection,[operation])


if __name__ == "__main__":
    print(demo())  # A={c,d,e}, O={a,b}, P={f}; m₂={c,d}
