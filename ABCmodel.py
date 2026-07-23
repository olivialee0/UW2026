import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import square
from PAM4 import call



#----- physical constants -----
a = 1e6 # 1/s
b = 1e-11 # cm^3/s
c = 1e-31 #cm^6/s
q = 1.6e-19 # C. set
V_qw = 1e-9 #cm^3
k = q*V_qw


#--- time array configuration ---
T = 1e-3 #0.01
tspan = [0,5*T]

f = 1/T
omega = f*2*np.pi
h = 1e-8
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
def solveIVP(f, t, x0, euler, u, h):
    
    x_out = np.zeros(len(t))
    x_out[0] = x0
    for i in range(len(t) - 1): 
        x_out[i+1] = euler(f, t[i], u[i], x_out[i], h) #steps through t array and get each step x. initially, (f, 0, -2.42e^-16,1)

    return t, x_out

def euler(f, tn, un, xn, h):
    x_i =xn + h*f(tn, un, xn)  
    return x_i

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

y_in,y_PAM4 = generate_y_in(t,T,h)
txt_file(y_in, "y_in.txt")

# get current from y_in
ydot,u_out = reverse(y_in)
txt_file(u_out, "u_out:input current.txt")
txt_file(ydot, "ydot.txt")


# euler's
x0 = np.sqrt(y_in[0]/b)
u = u_out
t_out,x_out = solveIVP(f, t, x0, euler, u, h)
txt_file(x_out, "x_out.txt")

# y out
y_out = yout(t_out, x_out)
txt_file(y_out, "y_out_must match y_in.txt")

# error propagation
error = y_in - y_out

'''
Group4: Prove y_in = y_out

fig1, (ax1, ax2, ax3,ax4,ax5) = plt.subplots(1,5)
ax1.plot(t,y_in)
ax1.set_title('y_in')
ax2.plot(t,u_out)
ax2.set_title('u_out')
ax3.plot(t,y_out)
ax3.set_title('y_out')
ax4.plot(t,error)
ax4.set_title('error')
ax5.plot(t,y_PAM4)
ax5.set_title('PAM4')
plt.show()
'''

u_out_y_in_diff = u_out - y_in
#plt.plot(t,u_out_y_in_diff)
#plt.show()

fig2, (ax6, ax7, ax8, ax9) = plt.subplots(4,1)
ax6.plot(t,y_in, color = 'red', label = 'y_in (PAM4 after transformation)')
ax7.plot(t,u_out, color = 'blue' , label = 'u_out (Input current)')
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


