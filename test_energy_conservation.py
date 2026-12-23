"""Legacy filename: circular energy identity, not trajectory conservation."""
import unittest
from math import isclose
from newton_relational import NewtonTwoBody


def test_circular_orbit_energy():
    system = NewtonTwoBody(1.989e30, 5.972e24, 1.496e11)
    u = system.potential_energy()
    # Independent formula for relative kinetic energy in center-of-mass frame.
    kinetic = system.reduced_mass() * system.circular_orbital_velocity()**2 / 2
    assert isclose(kinetic + u, system.total_energy_circular_orbit(), rel_tol=1e-12)
    assert isclose(kinetic, -u/2, rel_tol=1e-12)
    print("Circular energy identity passed (not dynamical conservation).")


class EnergyTests(unittest.TestCase):
    def test_energy_identity(self):
        test_circular_orbit_energy()


if __name__ == "__main__":
    unittest.main()
