# Plan

## Task classification

This is a trace-based quadric identification and sketching problem.
The required quantity is the name, standard form, vertex, axis, and opening direction of the surface.
The figure family is one trace-based 3D wireframe panel.

## Steps

1. Compute the traces in the coordinate planes and identify each conic.
2. Compute the traces in the parallel planes and identify each conic.
3. Read the standard form, the vertex, the axis, and the opening direction.
4. Verify the equations with SymPy and with independent numerical sampling.
5. Plot one wireframe with three highlighted trace curves.
6. Build the standalone HTML page and inspect the page and the figure.

## Figure list

- `part1_figure1.png` answers one question: how do the three trace families assemble the surface?
  The red curve is the trace in $z=0$, the blue curve is the trace in $y=0$, and the teal curve is the trace in $x=4$.
