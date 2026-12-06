from sympy import *
from sympy.abc import x,y,z,t,n
expr = exp(x) - 5*x**3 + 6*x**2 - 4 - sin(x**2 + 3)

d_expr = diff(expr,x)

need_input= True
while need_input == True:
    try:
        x0= float(input("Pick a value of x0:"))
        if x0 > 999999999999999999999:
                 print(float(input("Pick a value of x0:")))
        else:
            need_input==False
            break
    except ValueError:
        print("Pick a number")

answer = True

while answer== True:
    res_expr= expr.subs(x,x0)
    res_d_expr= d_expr.subs (x,x0)
    if abs(res_d_expr) < 0.000000000000000000000001:
        print("Derivative is too close to zero")
        break
    x1 = x0 - ((res_expr/res_d_expr))
    
    if abs(x1-x0) < 0.000000000001:
        print("Solution",x1)
        answer=False
    x0=x1
