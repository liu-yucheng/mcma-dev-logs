# Plan

## Classification

The task is a graphing-device surface drawing and identification task.
It has one part. The answer must give the CAS command, describe the solid that the command draws, and verify the boundary independently.

## Quantities to find

1. The curve where the two paraboloids meet.
2. The inequalities that describe the enclosed solid in Cartesian and cylindrical coordinates.
3. A graphing command and a clean rendering of the solid.
4. The volume as a consistency check.

## Figures

| Figure | File | Question that the figure answers |
| --- | --- | --- |
| 1 | `attempt/part1_figure1.png` | What does the closed solid bounded by the two paraboloids look like? |

## Method

1. Equate the boundary heights in cylindrical coordinates.
2. Solve for the common radius and height with SymPy.
3. Check membership, boundary residuals, and the volume numerically.
4. Draw both caps as one closed CAS surface in a boxed frame.
5. Embed the figure and the full derivation in `attempt.html`.
