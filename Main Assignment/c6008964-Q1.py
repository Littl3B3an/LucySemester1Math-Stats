1a) 
i)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',') #This is to access and use the data in the csv file.
from sympy import *
from sympy.abc import x

a1,a2,a3,a4,a5 = data[:,0] #This is to tell python what parts of the data I want to use

f = a1*cos(a2*x + a3) + a4*exp(-a5*x) 

print(f.subs(x,7))

Answer- -2.13133208133359

ii)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

a1,a2,a3,a4,a5 = data[:,0]

f = a1*cos(a2*x + a3) + a4*exp(-a5*x)

d_f= diff(f,x) #To differentiate the function

dd_f=diff(d_f,x) #To differentiate the function again

print(dd_f)

Answer- -36.0*cos(3.0*x + 2.0) + 245.0*exp(-7.0*x)

iii)
Code -
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

a1,a2,a3,a4,a5 = data[:,0]

f = a1*cos(a2*x + a3) + a4*exp(-a5*x)

i_f= integrate(f,(x,2*10**1/2,np.pi))

print(i_f)

Answer - -1.94763214429085

b)
i)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

A = data[:,1:6]

print(np.linalg.matrix_power(A,4)) 

ii)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

A = data[:,1:6]

print(np.linalg.det(A))

iii)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

A = data[:,1:6]

print(np.linalg.inv(A))

iv)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

A = data[:,1:6]

a,v=np.linalg.eig(A)

print(a)

print(v)

v)
Code-
import numpy as np
data= np.loadtxt('input.csv',delimiter=',')
from sympy import *
from sympy.abc import x

A = data[:,1:6]

a,v=np.linalg.eig(A)

print(a)

print(v)

v1 = v[:,0]

v2 = v[:,1]

v3= v[:,2]

v4= v[:,3]

v5= v[:,4]

print(v1)

print(v2)

print(v3)

print(v4)

print(v5)
