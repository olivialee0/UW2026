import numpy as np
from scipy.interpolate import interp1d


# Known data `:w
# points
x = np.array([0, 1, 2, 3, 4])
y = np.array([1, 3, 2, 5, 4])

# Create interpolating function (linear by default)
f = interp1d(x, y)

# Estimate y at a new x-value (e.g., x = 1.5)
y_new = f(1.5) 
print(f)
print(y_new)