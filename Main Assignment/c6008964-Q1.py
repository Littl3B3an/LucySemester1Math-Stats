1a)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

a1,a2,a3,a4,a5 = data[:,0]

f = a1*cos(a2*x + a3) + a4*exp(-a5*x)

print(f.subs(x,7))

Answer- -2.13133208133359

1b)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

a1,a2,a3,a4,a5 = data[:,0]

f = a1*cos(a2*x + a3) + a4*exp(-a5*x)

1c)
1c)
d_f= diff(f,x)

dd_f=diff(d_f,x)

print(dd_f)

Answer- -36.0*cos(3.0*x + 2.0) + 245.0*exp(-7.0*x)
