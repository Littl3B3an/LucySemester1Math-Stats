from sympy import *
from sympy.abc import x,y,z,t,n
expr = exp(x) - 5*x**3 + 6*x**2 - 4 - sin(x**2 + 3)

d_expr = diff(exp(x) - 5*x**3 + 6*x**2 - 4 - sin(x**2 + 3))
