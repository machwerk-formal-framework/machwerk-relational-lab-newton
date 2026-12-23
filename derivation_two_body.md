# Newtonian two-body reference calculation

This is a conditional calculation within classical Newtonian mechanics, not a derivation of gravity from MACHWERK.

For two positive point masses m₁, m₂ and separation r > 0, with externally supplied G:

- Attraction magnitude F = G m₁ m₂ / r².
- Potential U = −G m₁ m₂ / r (zero at infinity).
- Reduced mass μ = m₁m₂/(m₁+m₂).
- Relative circular speed v = √[G(m₁+m₂)/r], from the Newtonian relative equation of motion.
- Total center-of-mass-frame energy E = μv²/2 + U = U/2 for circular orbits.

The force and potential are finite at each positive finite r in exact arithmetic, but unbounded as r approaches zero. The circular-orbit identity does not establish conservation along a trajectory or the validity domain m₂. A numerical overflow is a floating-point failure, not a physical boundary.

The ordered input triple (m₁,m₂,r) is not a TRD triangle: masses and distances are not commensurable. Use three positive rates or three independently evaluated force magnitudes in the same unit for a comparison triangle. Closure of ratios derived from those values is an identity; a third independently obtained edge provides a consistency check.

The symmetric output map cannot distinguish swapped labelled masses. A separate finite projection example in boundary_model.py demonstrates all four typed boundaries and greatest-fixed-point validity. No claim is made that its discrete states represent actual orbit evolution.
