"""Verify the mass, center of mass, and moment of inertia for 15.7.50."""
import mpmath as mp
mp.mp.dps = 30
M = mp.quad(lambda y: mp.mpf(28)*y**3/81*mp.sqrt(9-y**2), [0, 3])
Mxy = mp.quad(lambda y: mp.mpf(28)*y**3/81*(9-y**2)/2, [0, 3])
Mxz = mp.quad(lambda y: y*mp.mpf(28)*y**3/81*mp.sqrt(9-y**2), [0, 3])
Myz = mp.quad(lambda y: mp.mpf(19)*y**4/324*mp.sqrt(9-y**2), [0, 3])
Iz = mp.quad(lambda y: mp.mpf(436)*y**5/1215*mp.sqrt(9-y**2), [0, 3])
print('M=', M, 'Mxy=', Mxy, 'Mxz=', Mxz, 'Myz=', Myz, 'Iz=', Iz)
print('center=', Myz/M, Mxz/M, Mxy/M)
assert abs(M - mp.mpf(56)/5) < 1e-19
assert abs(Myz/M - 855*mp.pi/7168) < 1e-18
assert abs(Mxz/M - 45*mp.pi/64) < 1e-18
assert abs(Mxy/M - mp.mpf(15)/16) < 1e-19
assert abs(Iz - mp.mpf(10464)/175) < 1e-18
print('rounded: M=11.200, xbar=0.375, ybar=2.209, zbar=0.938, Iz=59.794')
