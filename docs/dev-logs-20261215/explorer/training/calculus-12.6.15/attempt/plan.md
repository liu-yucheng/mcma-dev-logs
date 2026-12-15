# Plan

## Task classification

The task is one quadric surface identification with a required sketch from traces.
The problem has one part and one figure.

## Sub-problems

1. Put the equation in standard form.
   Find the signs of the squared terms and the semiaxes.
2. Compute the traces in planes parallel to the three coordinate planes.
   Find the trace family, its parameter range, and its boundary cases.
3. Identify the surface from the traces.
   Find the name, the axis, the opening directions, and the vertices.
4. Sketch the surface with its highlighted traces.
   Find the geometry and the relative proportions in one 3D trace figure.

## Figure list

- `part1_figure1.png`: trace-based surface identification figure.
  Question that the figure answers: How do one circular trace and two hyperbolic trace
  families join into a two-sheeted hyperboloid about the $y$-axis?

## Verification scripts

- `part1_step1.py`: standard form, sign check, and numerical residual check.
- `part1_step2.py`: symbolic and numerical verification of every trace family.
- `part1_step3.py`: surface classification, vertex check, and sampling check.
