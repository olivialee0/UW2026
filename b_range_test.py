import numpy as np
import matplotlib.pyplot as plt




"""
for b = 1e[i] from 1 to 10 test when it will give 1e31 for ydot with s(t) equation 

"""

#### constants

#----- physical constants -----
a = 1e6 # 1/s
b = 5e-12 # cm^3/s
c = 1e-31 #cm^6/s
q = 1.6e-19 # C. set
V_qw = 2.7e-10 #cm^3 for LED chip when thickness = 3nm, width = 3mm, and length = 3mm
k = q*V_qw


#--- time array configuration ---
T = 10e-9
tspan = [0,5*T] #0 ~ 0.005 where each symbol lasts 0.001

f = 1/T
omega = f*2*np.pi
h = 1e-13
t = np.arange(tspan[0], tspan[1]+h, h) # [1e-9/1e-13]

####


def generate_PAM4(t,samples_per_symbol):

    """
    Docstring for generate_PAM4
    
    :param t: Description
    :param samples_per_symbol: number of symbols 
    """

    N = len(t) 
    N_symbols = int(np.ceil(N/samples_per_symbol))
    bits = np.random.randint(0,2,2*N_symbols) # creates 2*N many bits

    #bits = np.random.randint(0,2,2*N_symbols)

    # make into group of two
    sets = bits.reshape(-1,2) #[[int(bits[i]),int(bits[i+1])] for i in range(0,N,2)]

    # assign y values
    y = np.zeros(N_symbols)#N_symbols)
    for i in range(len(y)):
        if np.array_equal(sets[i], [0,0]):
            y[i] = 0
        elif np.array_equal(sets[i],[0,1]):
            y[i] = 1
        elif np.array_equal(sets[i],[1,0]):
            y[i] = 2
        else:
            y[i] = 3

    # repeat to make rectangular pulse
    y_rect = np.repeat(y,samples_per_symbol)
    y_rect = y_rect[:len(t)]
    x_points = t
    return x_points, y_rect


# arctan attempt

def s(x0, x1, x_points, y0, y1,b):
    """
    calcualste smooth transition values from x0 to x1
    """
    x = x_points[x0:x1+1]
    x0_val = x_points[x0]
    x1_val = x_points[x1]
    m = (x0_val + x1_val)/ 2
    h = (x1_val - x0_val)/ 2 #in case it hits 0, maybe I should add small constants (shift)
    
    f = ((np.arctan(b * (x - m))) / (2 * np.arctan(b * h))) + 0.5
    y = y0 + (y1 - y0) * f
    return y


def func(x0, x1, x_points, y0, y1,y_new,b):
    """
    Replace y_new[x0:x1+1 range] with a arctan transition
    """
    transition = s(x0, x1, x_points, y0, y1,b)
    y_new[x0:x1 + 1] = transition
    return y_new

def call(t, samples_per_symbol,b): # t gets h
    x_points, y_rect = generate_PAM4(t,samples_per_symbol)
    y_new = y_rect.copy()
    n = samples_per_symbol//6

    # only loop to second-to-last element
    for idx in range(len(y_rect) - 1):

    # detect a change
        if y_rect[idx] != y_rect[idx + 1]:

            start = max(0, idx - n)
            end = min(len(y_rect) - 1, idx + n)

            y0 = y_rect[start]
            y1 = y_rect[end]

            y_new=func(start, end, x_points, y0, y1,y_new,b)
            y_new_scaled = (y_new + 1) * 1e25
            y_rect_scaled = (y_rect + 1) * 1e25 

    return y_new_scaled , y_rect_scaled #, x_points


def reverse(y):
    ydot = np.gradient(y, t)  # derivative equation
    x = np.sqrt(y/b)
    u_out = ((((1/2)*(1/np.sqrt(b*y))*ydot) + a*x + b*(x**2) + c*(x**3))*k) 
    return ydot,u_out

b = 0
for i in range(0,11):
    b = 10**i
    y_new, y_rect = call(t,int(T/h),b)
    ydot, u_out = reverse(y_new)
    plt.plot(t, ydot)
    plt.show()
    