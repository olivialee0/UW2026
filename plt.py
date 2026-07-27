import matplotlib.pyplot as plt
import numpy as np

t = np.arange(0, 5e-6, 1e-9)

waveform_data =np.loadtxt("current_sample.txt")

plt.plot(t,waveform_data)
plt.show()