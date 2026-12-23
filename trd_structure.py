"""Three-edge comparison of positive, commensurable quantities.

An independently measured third edge permits a closure check. Ratios
calculated from the same three values satisfy closure identically.
"""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class TRD:
    """Three values expressed in the same unit (not masses plus a length)."""
    a: float
    b: float
    c: float

    def __post_init__(self):
        if not all(math.isfinite(x) and x > 0 for x in self.as_tuple()):
            raise ValueError("TRD values must be finite and positive")

    def as_tuple(self):
        return self.a, self.b, self.c

    def scale(self, factor):
        if not math.isfinite(factor) or factor <= 0:
            raise ValueError("Scale must be finite and positive")
        return TRD(*(factor * x for x in self.as_tuple()))

    def swap(self):
        return TRD(self.b, self.c, self.a)

    def norm(self):
        """Euclidean norm; not invariant under scaling."""
        return math.hypot(*self.as_tuple())

    def relational_ratio(self):
        ratios = {"a/b": self.a/self.b, "b/c": self.b/self.c, "c/a": self.c/self.a}
        if not all(math.isfinite(x) and x > 0 for x in ratios.values()):
            raise ArithmeticError("Ratio outside floating-point range")
        return ratios

    def invariant_sum(self):
        """Legacy name: invariant under permutations only, not scaling."""
        return sum(self.as_tuple())

    def invariant_product(self):
        """Legacy name: invariant under permutations only, not scaling."""
        return math.prod(self.as_tuple())


def closure_residual(q12, q23, q31):
    """Log cycle residual of three positive observed edge ratios.

    Zero means closure in exact arithmetic. A tolerance for independently
    observed edges must come from the measurement uncertainty model.
    """
    if not all(math.isfinite(q) and q > 0 for q in (q12,q23,q31)):
        raise ValueError("Edges must be positive finite dimensionless ratios")
    return math.fsum(math.log(q) for q in (q12,q23,q31))
