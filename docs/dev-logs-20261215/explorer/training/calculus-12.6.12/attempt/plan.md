# Plan

The task asks for two results: a trace-based sketch and the identification of
the surface.

1. Set the surface equal to zero. Rearrange the equation as
   \(y^2=9x^2+z^2\), and compare it with the standard forms of quadric
   surfaces. Check the signs of the quadratic form with SymPy.
2. Compute the traces in planes parallel to each coordinate plane.
   - In \(y=k\), obtain \(9x^2+z^2=k^2\). For \(k\ne0\), this is an ellipse with
     semiaxes \(|k|/3\) and \(|k|\). For \(k=0\), it is the single point
     \((0,0,0)\).
   - In \(z=k\), obtain \(y^2-9x^2=k^2\). For \(k=0\), this is the line pair
     \(y=\pm3x\). For \(k\ne0\), it is a hyperbola opening along the \(y\)-axis.
   - In \(x=k\), obtain \(y^2-z^2=9k^2\). For \(k=0\), this is the line pair
     \(y=\pm z\). For \(k\ne0\), it is a hyperbola opening along the \(y\)-axis.
3. Identify the surface as an elliptic cone with axis the \(y\)-axis and vertex
   \((0,0,0)\). Verify the parameterization and all trace residuals exactly and
   numerically.
4. Draw one trace-based figure. The figure answers this question: how do the
   elliptical horizontal trace, the two vertical trace line pairs, and the
   two-nappe wireframe assemble into the elliptic cone?

The figure list contains one panel:

- `part1_figure1.png`: a pale gray wireframe of both nappes, a red ellipse in
  \(y=2\), a blue trace pair in \(x=0\), and a teal trace pair in \(z=0\).
