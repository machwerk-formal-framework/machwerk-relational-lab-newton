"""Newtonian two-body reference formulas in SI units, not TRD-derived laws."""

import math


G = 6.67430e-11  # gravitational constant (m^3 kg^-1 s^-2)


class NewtonTwoBody:
    """Two positive masses (kg), separation (m); G is supplied externally."""

    def __init__(self, m1: float, m2: float, r: float):
        if not all(math.isfinite(x) and x > 0 for x in (m1, m2, r)):
            raise ValueError("Masses and separation must be finite and positive")
        self._m1, self._m2, self._r = m1, m2, r

    @property
    def m1(self):
        return self._m1

    @property
    def m2(self):
        return self._m2

    @property
    def r(self):
        return self._r

    def gravitational_force(self):
        """
        F = G m1 m2 / r^2
        """
        return G * self.m1 * self.m2 / (self.r ** 2)

    def potential_energy(self):
        """
        U = - G m1 m2 / r
        """
        return -G * self.m1 * self.m2 / self.r

    def reduced_mass(self):
        """
        μ = (m1 m2) / (m1 + m2)
        """
        return (self.m1 * self.m2) / (self.m1 + self.m2)

    def circular_orbital_velocity(self):
        """
        Relative speed v = sqrt(G (m1 + m2) / r)
        """
        return math.sqrt(G * (self.m1 + self.m2) / self.r)

    def total_energy_circular_orbit(self):
        """
        Total energy for circular orbit:
        E = - G m1 m2 / (2 r)
        """
        return -G * self.m1 * self.m2 / (2 * self.r)

    def structural_summary(self):
        """
        Returns symmetric model outputs, not a uniquely invertible state.
        """
        return {
            "force": self.gravitational_force(),
            "potential_energy": self.potential_energy(),
            "reduced_mass": self.reduced_mass(),
            "circular_velocity": self.circular_orbital_velocity(),
            "total_energy_circular": self.total_energy_circular_orbit(),
        }


if __name__ == "__main__":
    print(NewtonTwoBody(5.0, 3.0, 10.0).structural_summary())
