import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

num_symbols = 10
sps = 8

bits = np.random.randint(0, 2, num_symbols) # Our data to be transmitted, 1's and 0's
'''
sets = bits.reshape(-1,2) #[[int(bits[i]),int(bits[i+1])] for i in range(0,N,2)]
x = np.array([])
    # assign y values
for set in sets:
    if np.array_equal(set, [0,0]):
        x = np.append(x,0)
    elif np.array_equal(set,[0,1]):
        x = np.append(x,1)
    elif np.array_equal(set,[1,0]):
        x = np.append(x,2)
    else:
        x = np.append(x,3)
    
for bit in x:
    pulse = np.zeros(sps)
    pulse[0] = bit*2-1 # set the first value to either a 1 or -1
    x = np.concatenate((x, pulse)) # add the 8 samples to the signal
'''
x = np.array([1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0,2,2,2,2,2,2,2,2,0,0,0,0,0,0,0,0,1,1,1,1,1,1,1,1,0,0,0,0,0,0,0,0])
x_x = np.zeros(len(x))
i=0
for i in range(len(x)):
    x_x[i] = i+1

# Create our raised-cosine filter
num_taps = 101
beta = 0.35
Ts = sps # Assume sample rate is 1 Hz, so sample period is 1, so *symbol* period is 8
t = np.arange(num_taps) - (num_taps-1)//2
h = np.sinc(t/Ts) * np.cos(np.pi*beta*t/Ts) / (1 - (2*beta*t/Ts)**2)



x_shaped = np.convolve(x, h)
#plt.figure(2)
#plt.plot(x_shaped, '.-')
for i in range(num_symbols):
    x_axis = [i*sps+num_taps//2,i*sps+num_taps//2]
    y_axis = [0, x_shaped[i*sps+num_taps//2]]


fig ,(ax1,ax2,ax3) = plt.subplots(3,1)
ax1.step(x_x, x)
ax2.plot(t, h, '.')
ax3.plot(x_shaped, '.-')
ax3.plot(x_axis, y_axis)
plt.grid()
plt.show()