import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import square
from PAM4 import call
from scipy.integrate import solve_ivp



#----- physical constants -----
a = 1e6 # 1/s
b = 5e-12 # cm^3/s
c = 1e-31 #cm^6/s
q = 1.6e-19 # C. set
#volume is 3nm* 1.5mm * 1.5mm
V = 6.75e-9
V_qw = V*q#cm^3 for LED chip when thickness = 3nm, width = 3mm, and length = 3mm, 1.5mm * 1.5mm
k = V_qw


#--- time array configuration ---
T = 900e-9
tspan = [0,5*T] #0 ~ 0.005 where each symbol lasts 0.001

f = 1/T
omega = f*2*np.pi
h = 1e-9
t = np.arange(tspan[0], tspan[1]+h, h) # [1e-9/1e-13]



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
    ydot = np.gradient(y, t)  # derivative equation
    x = np.sqrt(y/b)
    u_out = ((((1/2)*(1/np.sqrt(b*y))*ydot) + a*x + b*(x**2) + c*(x**3))*k) 
    return ydot,u_out

'''
Group 3: solve for y_out using RK4 or Euler and u_out

using Euler
'''
def solveIVP(f, t, x0, u, h):
    def ode(ti, x):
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
txt_file(t, "t.txt")

y_in,y_PAM4 = generate_y_in(t,T,h)
txt_file(y_in, "y_in.txt")


# get current from y_in
ydot,u = reverse(y_in)
#u_out = u_out * 0.1
txt_file(u, "u_out:input current.txt")


txt_file(ydot, "ydot.txt")


# euler's
x0 = np.sqrt(y_in[0]/b)
t_out,x_out = solveIVP(f, t, x0, u, h)
txt_file(x_out, "x_out.txt")

# y out
y_out = yout(t_out, x_out)
txt_file(y_out, "y_out_must match y_in.txt")

# error propagation
#error = y_in - y_out
u_out_y_in_diff = u - y_in
#plt.plot(t,u_out_y_in_diff)
#plt.show()

fig2, (ax6, ax7, ax8, ax9) = plt.subplots(4,1)
ax6.plot(t,y_in, color = 'red', label = 'y_in (PAM4 after transformation)')
ax7.plot(t,u, color = 'blue' , label = 'u_out (Input current)')
ax6.plot(t,y_out, color = 'green', label = 'y_out (Output y)')
#ax6.plot(t,error, color = 'yellow', label='error')
ax6.plot(t,y_PAM4, color = 'black', label = 'PAM4')
ax8.plot(t, ydot, color = 'orange', label = 'ydot')
ax9.plot(t,x_out, label = 'xout(produced carrier density)')

ax6.legend()
ax7.legend()
ax8.legend()
ax9.legend()
plt.show()



'''
current txt file generation

midpoints = 500, 1500, 2500, 3500
if first one is 1e25 then 00 if last one is 4e25 11 -> current for 0011

midpoints = np.array([500,1500,2500,3500,4500])
u_copy = u

j = 0
k = midpoints[j]

while j < 4:
    if y_PAM4[k] == 1e25:
        if y_PAM4[midpoints[j+1]] == 1e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0000.txt")
        elif y_PAM4[midpoints[j+1]] == 2e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0001.txt")
        elif y_PAM4[midpoints[j+1]] == 3e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0010.txt")
        elif y_PAM4[midpoints[j+1]] == 4e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0011.txt")
    if y_PAM4[k] == 2e25:
        if y_PAM4[midpoints[j+1]] == 1e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0100.txt")
        elif y_PAM4[midpoints[j+1]] == 2e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0101.txt")
        elif y_PAM4[midpoints[j+1]] == 3e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0110.txt")
        elif y_PAM4[midpoints[j+1]] == 4e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i0111.txt")   
    if y_PAM4[k] == 3e25:
        if y_PAM4[midpoints[j+1]] == 1e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1000.txt")
        elif y_PAM4[midpoints[j+1]] == 2e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1001.txt")
        elif y_PAM4[midpoints[j+1]] == 3e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1010.txt")
        elif y_PAM4[midpoints[j+1]] == 4e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1011.txt")
    if y_PAM4[k] == 4e25:
        if y_PAM4[midpoints[j+1]] == 1e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1100.txt")
        elif y_PAM4[midpoints[j+1]] == 2e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1101.txt")
        elif y_PAM4[midpoints[j+1]] == 3e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1110.txt")
        elif y_PAM4[midpoints[j+1]] == 4e25:
            txt_file(u_copy[midpoints[j]:midpoints[j+1]], "i1111.txt")   
    j = j+1  
            

'''        




#plt.plot(t,y_in)


'''
RK4 trials
'''

'''
def forward(t,u_out):
    y0 = [5.0]           
    t_eval = np.linspace(0, 5, 50)
    n = solve_ivp(model, t, y0, t_eval=t_eval, method='RK45')
    print(n)
    y = b * n**2
    plt.plot(t,y_in,color = 'red')
    plt.show()
    return y

def model(t,u,x):
    return ((k*u - a*x - b*x**2 - c*x**3))

'''
'''
def rk4_single_step(func, dt, t0, y0):
    f1 = func(t0,y0)
    f2 = func(t0 + dt/2, y0 + (dt/2)*f1)
    f3 = func(t0 + dt/2, y0 + (dt/2)*f2)
    f4 = func(t0 + dt, y0 + dt*f3)
    y_out = y0 + (dt/6) + (f1+f2*2 + f3*2 + f4)
    return y_out
'''

'''
Group4: Prove y_in = y_out
'''


