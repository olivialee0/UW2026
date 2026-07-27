import numpy as np
import matplotlib.pyplot as plt
#from scipy.interpolate import CubicSpline, PchipInterpolator, BPoly
import math


# generate bits
def txt_file(input,output_name):
    with open(output_name, 'w') as file:
        for val in input:
            file.write(f"{val}\n")
    
def generate_PAM4(t,samples_per_symbol):

    """
    Docstring for generate_PAM4
    
    :param t: Description
    :param samples_per_symbol: number of symbols 
    """

    N = len(t) 
    bits = np.zeros(N)
    
    N_symbols = int(np.ceil(N/samples_per_symbol)) # 5
    bits = np.random.randint(0,2,2*N_symbols) # creates 2*N many bits

    # make into group of two
    sets = bits.reshape(-1,2) #[[int(bits[i]),int(bits[i+1])] for i in range(0,N,2)]

    # assign y values
    y = np.zeros(N_symbols)#N_symbols)
    for i in range(len(y)):
        if np.array_equal(sets[i], [0,0]):
            y[i] = 1e25
        elif np.array_equal(sets[i],[0,1]):
            y[i] = 2e25
        elif np.array_equal(sets[i],[1,0]):
            y[i] = 3e25
        else:
            y[i] = 4e25

    # repeat to make rectangular pulse
    y_rect = np.repeat(y,samples_per_symbol)
    y_rect = y_rect[:len(t)]
    x_points = t
    


    '''
    q = 0
    r = N/32
    while q < N:
        if q < r:
            bits[q] = 0
        elif q <2*r:
            bits[q] = 0

        elif q < 3*r:
            bits[q] = 0
        elif q < 4*r:
            bits[q] = 1

        elif q < 5*r:
            bits[q] = 0
        elif q < 6*r:
            bits[q] = 2

        elif q < 7*r:
            bits[q] = 0
        elif q < 8*r:
            bits[q] = 3


        elif q < 9*r:
            bits[q] = 1
        elif q < 10*r:
            bits[q] = 0

        elif q < 11*r:
            bits[q] = 1
        elif q < 12*r:
            bits[q] = 1

        elif q < 13*r:
            bits[q] = 1
        elif q < 14*r:
            bits[q] = 2

        elif q < 15*r:
            bits[q] = 1
        elif q < 16*r:
            bits[q] = 3


        elif q < 17*r:
            bits[q] = 2
        elif q < 18*r:
            bits[q] = 0

        elif q < 19*r:
            bits[q] = 2
        elif q < 20*r:
            bits[q] = 1

        elif q < 21*r:
            bits[q] = 2
        elif q < 22*r:
            bits[q] = 2

        elif q < 23*r:
            bits[q] = 2
        elif q < 24*r:
            bits[q] = 3


        elif q < 25*r:
            bits[q] = 3
        elif q < 26*r:
            bits[q] = 0

        elif q < 27*r:
            bits[q] = 3
        elif q < 28*r:
            bits[q] = 1

        elif q < 29*r:
            bits[q] = 3
        elif q < 30*r:
            bits[q] = 2

        elif q < 31*r:
            bits[q] = 3
        elif q < 32*r:
            bits[q] = 3
        q = q + 1

    return t,bits
    '''
    return x_points, y_rect


# arctan attempt

def s(x0, x1, x_points, y0, y1):
    """
    calcualste smooth transition values from x0 to x1
    """

    b =5.5e7
    x = x_points[x0:x1+1]
    x0_val = x_points[x0]
    x1_val = x_points[x1]
    m = (x0_val + x1_val)/ 2
    h = (x1_val - x0_val)/ 2 #in case it hits 0, maybe I should add small constants (shift)
    
    f = ((np.arctan(b * (x-m))) / (2 * np.arctan(b*h))) + 0.5
    y = y0 + (y1-y0) * f
    df = (b / (2 * np.arctan(b) * (1 + (b * (x - m))**2)))
    dy = (y1-y0) * df
    return y,dy


def func(x0, x1, x_points, y0, y1,y_new,dy_hand):
    """
    Replace y_new[x0:x1+1 range] with a arctan transition
    """
    transition, dy= s(x0, x1, x_points, y0, y1)
    y_new[x0:x1+1] = transition
    dy_hand[x0:x1+1] = dy
    
    return y_new, dy_hand

def call(t, samples_per_symbol): # t gets h
    x_points, y_rect = generate_PAM4(t,samples_per_symbol)
    y_new = y_rect.copy()
    dy_hand = np.zeros(len(t))
    n = samples_per_symbol//5

    # only loop to second-to-last element
    for idx in range(len(y_rect) - 1):

    # detect a change
        if y_rect[idx] != y_rect[idx + 1]:

            start = max(0, idx-n)
            end = min(len(y_rect)-1, idx+n)

            y0 = y_rect[start]
            y1 = y_rect[end]

            y_new,dy_hand=func(start, end, x_points, y0, y1,y_new,dy_hand)

    plt.plot(t,y_new)
    plt.show()   
    plt.plot(t,dy_hand)
    txt_file(dy_hand,"dy.txt")
    plt.show()

    return y_new , y_rect #, x_points


