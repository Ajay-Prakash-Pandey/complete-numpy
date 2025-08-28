import numpy as np
from numpy import random as r
#Random

# rand() creates an array of the given shape and populates it with random samples from a uniform distribution over [0, 1).
arr = r.rand(3, 4)
print(arr)

# randn() creates an array of the given shape and populates it with random samples from a standard normal distribution (mean 0, variance 1).
arr = r.randn(3, 4)
print(arr)

# randf() creates an array of the given shape and populates it with random samples from a uniform distribution over [0, 1).
arr = r.ranf(4)
print(arr)

# randint() creates an array of the given shape and populates it with random integers from the "low" (inclusive) to "high" (exclusive).
arr = r.randint(0, 10, (3, 4))
print(arr)


