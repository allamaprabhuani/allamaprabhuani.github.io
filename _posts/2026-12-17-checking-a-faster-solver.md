---
layout: post
title: "What would I check before calling a fracture solver faster?"
subtitle: "In one PhAST example, the better estimate of fracture energy gave the worse prediction at 88 points we kept out of the fit."
date: 2026-12-17
tags: [research, phase-field, inverse-problems, PhAST]
---

Suppose I offer you two estimates of the fracture energy of a plate. One is closer to the value I used to simulate the experiment. The other does a better job of predicting how the plate moved at places I haven't shown you. Which estimate would you keep?

That choice comes up in a [published PhAST example](https://doi.org/10.1016/j.cma.2026.119547). It matters when timing a solver because we need to agree on what counts as a good answer before starting the clock.

## One plate, two meshes

We simulated a 40 mm square plate with a 20 mm notch extending in from one edge. We set the fracture energy, <i>G</i><sub>c</sub>, to 0.003 N/mm. This is the energy needed to create a unit area of crack. We recorded displacements at eight times between 10 and 30 microseconds.

Now turn the problem around. Given those displacements, can we work out the fracture energy? We used 263 points to fit it and set aside 88 to check the prediction. We also changed the mesh. The simulation that supplied the readings used a mesh spacing of 0.125 mm. The fit used 0.1875 mm, so it couldn't simply repeat the original calculation on the same grid.

The gradient-based fit started at 0.006 N/mm, twice the known value. Automatic differentiation told us how the displacement mismatch would change with a small change in fracture energy. With just one unknown, we could also use Brent's method, which searches for a minimum without asking for a gradient.

## The ranking changes

Brent's method came closer to the known fracture energy: **1.65% error**, compared with **2.22%** for the gradient-based fit. It also had a slightly smaller displacement error at the 263 fitting points, 5.94% against 6.01%.

At the 88 points we kept aside, the order reversed. The gradient-based fit gave **0.99% displacement error**, compared with **1.21%** for Brent's method.

I'd be careful with that 0.99%. It's the norm of the displacement differences divided by the norm of the reference displacements, combining the check points and observation times. It doesn't say that every point was within 1%, or tell us what happened along the rest of the crack path.

Changing the mesh tests one source of numerical disagreement. Both calculations still use the same fracture model. A good fit to these synthetic readings cannot tell us whether that model describes a laboratory specimen.

## How I'd time a proposed change

The [recorded results](https://github.com/CEMS-Lab/PhAST/blob/599157fa2ada71887ce59949ea8f4eab69d47303/examples/inverse/cross_mesh_toughness/recorded_results.json) compare two ways of fitting a parameter. They don't tell us how much time a faster implementation of the solver would save. Here's the test I'd run next.

1. Keep the [original observations and fitting setup](https://github.com/CEMS-Lab/PhAST/tree/599157fa2ada71887ce59949ea8f4eab69d47303/examples/inverse/cross_mesh_toughness) fixed. Run the same gradient-based fit with each solver, starting at 0.006 N/mm on the same hardware. Only the solver implementation changes.
2. Before timing, set acceptable errors for both fracture energy and withheld displacement. Stop each fit using the same rule based on the fitting data alone. Only then look at the 88 check points. Using them to decide when to stop would make them part of the fit.
3. Repeat the runs and report the median wall time for the entire fit, the number of solver evaluations and both errors. Report any runs that miss either target alongside the timings.

A quicker forward calculation could still leave me waiting longer for the material estimate if the optimiser needs more attempts. That's why I'd put the time to recover the fracture energy alongside the [forward benchmarks](/research/benchmarks/).
