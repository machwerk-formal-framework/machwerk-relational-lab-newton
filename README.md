# MACHWERK Relational Lab: Newton

A small, dependency-free Python laboratory for **conditional Newtonian reference calculations** and mathematical consistency diagnostics aligned with MACHWERK, second edition.

It does not derive gravity, a time-free physical theory, trajectories, or experimental predictions from TRD. Force, potential, circular relative speed and energy are calculated using supplied Newtonian laws and SI units.

## Run

```sh
python3 newton_relational.py
python3 relational_analysis.py
python3 test_energy_conservation.py
python3 relational_orbit_scan.py
python3 structural_perturbation.py
python3 boundary_model.py
python3 -m unittest discover -v
```

- **newton_relational.py**: Newtonian formulas; labelled positive masses and separation are not a TRD cycle.
- **trd_structure.py**: ratios of three positive commensurable values and log-cycle residual. Three separately obtained comparison edges can test closure; ratios computed from the same values close identically. Sum, product and norm are not scale invariants.
- **relational_analysis.py**: scaling checks of the supplied equations.
- **test_energy_conservation.py**: historical filename; tests the circular-orbit energy identity using kinetic plus potential energy, not conservation along dynamics.
- **relational_orbit_scan.py**: scan across different circular configurations, not an orbit trajectory.
- **structural_perturbation.py**: finite-difference sensitivity, not physical stability or boundary detection.
- **boundary_model.py**: a separate exact finite demonstration of projection fibers and operation-closed validity.
- **test_boundary_model.py**: regression tests, including non-injective symmetric Newton outputs.
- **derivation_two_body.md**: conditional Newtonian derivation and assumptions.

## Formal distinctions

For a fixed context, a partial projection Π:D→Y has D ⊆ U. The fiber of y is Π⁻¹({y}).

- Type 1: a defined one-sided start zero, e.g. h(x)=x on [0,∞).
- Type 2: a defined two-sided signed zero, e.g. s(x)=x on R.
- Type O: defined observation with multiple preimages.
- Type P: requested observation outside the projection domain.

Types 1 and 2 require a declared order/transition model and may overlap projection diagnostics. They are not necessarily geometric boundaries.

The singleton-fiber set A is not automatically m₂. With declared partial operations, m₂ is the greatest subset of A closed under all of those operations. The finite example contains an unambiguous state that exits A under an operation; it is excluded from m₂. A non-injective map can still support a fiber-invariant query. Δ₀ is a nonnumeric diagnosis/status, not infinity, zero or a numerical residual. CRA requires compatible domain, context, projection and comparison structure; no floating-point tolerance proves CRA.

TRD (Three-Reaction Dynamics) uses a minimum closed triangle of three comparison edges. For positive commensurable values x₁,x₂,x₃, their ratios obey (x₁/x₂)(x₂/x₃)(x₃/x₁)=1 by cancellation. There are two independent ratio coordinates; three independent observations can test closure. This is not a dynamical law.

## Reference

Stefan Schwarz, *MACHWERK — Formal Conditions of Physical Describability*, second edition:
https://doi.org/10.5281/zenodo.25557750

**Hardcover (second expanded edition):** 458 pages · ISBN 979-8-1563-2007-3 · [Amazon](https://www.amazon.de/dp/B0HXLKZNP7)

Formal reference repository: https://github.com/machwerk-formal-framework/machwerk-relational-physics

MIT license; original history retained.
