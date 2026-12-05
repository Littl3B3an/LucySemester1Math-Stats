from sympy import *
from sympy.abc import x,y,z,t,n
expr = exp(x) - 5*x**3 + 6*x**2 - 4 - sin(x**2 + 3)

d_expr = diff(expr,x)

import random

x0= random.randint(-10,10)

res_expr= expr.subs(x,x0)

res_d_expr= d_expr.subs (x,x0)
