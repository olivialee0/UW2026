import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import square
from scipy.integrate import solve_ivp
from PAM4 import call



#----- physical constants -----
a = 1e6 # 1/s
b = 1e-11 # cm^3/s
c = 1e-31 #cm^6/s
q = 1.6e-19 # C. set
V_qw = 1e-9 #cm^3
k = q*V_qw


#--- time array configuration ---
T = 1e-5 #0.01
tspan = [0,5*T]

freq = 1/T
omega = freq*2*np.pi
h = 1e-10
t = np.arange(tspan[0], tspan[1]+h, h) # [0,1,2,...,49]



#--- functions ---
'''
Group 1: set up output y_in

any output y_in should work, for now, we use sin(t)+2 so that we don't get negative values
    some examples:
    #y  = (1e-30)*np.sin(omega*t) + (1.5e-30)
    #y = square(omega*t) + 5
'''
def generate_y_in(t,T,h):
    samples_per_symbol = int(T/h)
    y , y_PAM4 =call(t, samples_per_symbol)
    return y, y_PAM4

'''
Group 2: Satisfy a(y) = u, the input signal u_out

using a(y) equation we found, find the input using using y and ydot, and x with respec to y.
'''
def reverse(y):
    ydot = np.gradient(y, t) # derivative equation
    x = np.sqrt(y/b)
    u_out = (((1/2)*(1/np.sqrt(b*y))*ydot) + a*x + b*(x**2) + c*(x**3))*k
    return ydot,u_out

'''
Group 3: solve for y_out using RK4 or Euler and u_out

using Euler
'''
def solveIVP(f, t, x0, u, h):
    def ode(ti, x):
        # Find the corresponding input u at the current time
        ui = np.interp(ti, t, u)
        return f(ti, ui, x)

    sol = solve_ivp(
        ode,
        (t[0], t[-1]),
        [x0],
        t_eval=t,
        method='RK45'  
    )

    return sol.t, sol.y[0]

def f(t, u, x):
    A = a*x
    B = b*(x**2)
    C = c*(x**3)
    x_i = (u/k - A - B - C)
    return x_i

def yout(t_out, x_out):
    y = b*(x_out**2)
    return y


def txt_file(input,output_name):
    with open(output_name, 'w') as file:
        for val in input:
            file.write(f"{val}\n")

#--- call functions

#--------

input_current = (square(omega*t-T)+3) * 1e-2
txt_file(input_current,"input_current.txt")
t_out,x = solveIVP(f, t, input_current[0], input_current, h)
txt_file(x, "x_out.txt")
y = yout(t_out,x)

txt_file(y,"y.txt")
fig, (ax1, ax2) = plt.subplots(1,2)
ax1.plot(t,input_current)
ax2.plot(t,y)
plt.show()
