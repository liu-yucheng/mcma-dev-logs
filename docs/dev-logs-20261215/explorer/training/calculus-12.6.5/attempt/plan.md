# Plan

## Task classification

The task asks for a description and a sketch of a quadric surface.
The surface is the parabolic cylinder $z = 1 - y^2$.
The figure family is the plain surface sketch or classification.
The figure has one 3D panel with a filled blue-violet surface and a fine dark mesh.

## Sub-problem

Part 1: Describe the surface $z = 1 - y^2$ and sketch it.
The quantity to find is the surface type, the standard form, the axis, the vertex line, and the opening direction.

## Figure list

Figure 1 answers one question: what is the three-dimensional shape of the surface, and how does it sit relative to the coordinate axes?

## Verification list

- `attempt/part1_step1.py` checks the standard form, the rank of the quadratic part, all three trace families, the ruling condition, the gradient, and a numerical sample.
- `attempt/part1_figure1.py` checks that every plotted point satisfies $y^2 + z - 1 = 0$ and saves the figure.
