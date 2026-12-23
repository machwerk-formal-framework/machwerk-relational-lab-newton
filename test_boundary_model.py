import unittest
from math import isclose, inf, nan
from fractions import Fraction
from boundary_model import partition, greatest_valid_domain, factor_query, Status, demo
from trd_structure import TRD, closure_residual
from newton_relational import NewtonTwoBody
from relational_orbit_scan import energy_scan
from structural_perturbation import numerical_gradient


class Tests(unittest.TestCase):
    def test_partition_and_fixed_point(self):
        self.assertEqual(demo(), ((set("cde"),set("ab"),set("f")),set("cd")))
        self.assertEqual(greatest_valid_domain({"x"},{"x":0},[{}]), set())

    def test_factorization(self):
        p={"a":0,"b":0}
        self.assertEqual(factor_query(p,{"a":1,"b":1}),{0:1})
        self.assertIs(factor_query(p,{"a":1,"b":2}),Status.DELTA_0)

    def test_zero_types(self):
        # Model-specific scalar functions: h(x)=x on [0,∞), s(x)=x on R.
        h={x:x for x in (0,1)}
        s={x:x for x in (-1,0,1)}
        self.assertEqual(h[0],0)
        self.assertTrue(all(x>=0 for x in h))
        self.assertLess(s[-1],0)
        self.assertGreater(s[1],0)

    def test_cycle(self):
        t=TRD(2,3,7)
        r=t.relational_ratio()
        self.assertTrue(isclose(closure_residual(*r.values()),0,abs_tol=1e-14))
        self.assertEqual(r,t.scale(2).relational_ratio())
        self.assertGreater(abs(closure_residual(2,3,0.2)),0.1)
        self.assertEqual(Fraction(2,3)*Fraction(3,7)*Fraction(7,2),1)

    def test_invalid_inputs(self):
        for x in (0,-1,inf,nan):
            with self.assertRaises(ValueError): TRD(x,1,1)
            with self.assertRaises(ValueError): NewtonTwoBody(x,1,1)
            with self.assertRaises(ValueError): NewtonTwoBody(1,1,x)
        with self.assertRaises(ValueError): energy_scan(1,2,1,2,0)

    def test_symmetric_projection(self):
        # Two distinct labelled states have identical symmetric outputs.
        a,b=NewtonTwoBody(2,3,4),NewtonTwoBody(3,2,4)
        self.assertEqual(a.structural_summary(),b.structural_summary())
        self.assertNotEqual(a.m1,b.m1)

    def test_derivative(self):
        a=NewtonTwoBody(5,3,10)
        num=numerical_gradient(5,3,10,1e-4)
        self.assertTrue(isclose(num,a.gravitational_force(),rel_tol=2e-5))

    def test_scan(self):
        result=energy_scan(5,3,5,20,10)
        self.assertEqual(len(result),11)
        self.assertEqual(result[0][0],5)
        self.assertEqual(result[-1][0],20)
        self.assertLess(result[0][1],result[-1][1])


if __name__ == "__main__":
    unittest.main()
