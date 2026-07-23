import numpy as np
import matplotlib.pyplot as plt

#if y = sin(t)
tspan = [0,10*3.14]
h = 10e-5
t = np.arange(tspan[0], tspan[1]+h, h) # [0,1,2,...,49]
y_in = (10e-11)*np.sin(t) + (10e-11)
plt.plot(t,y_in)


ydot = (10e-11)*np.cos(t) + (10e-11)
plt.plot(t,ydot, color = 'yellow')
plt.show()
x = np.arange(0,10,len(t))
u_out = ((1/(2))*((y_in)**-2)*ydot - x - (x**2) - (x**3))
plt.plot(t,u_out, color = 'green')
plt.show()
