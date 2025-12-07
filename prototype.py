import numpy as np
import time

# Matrix size
N = 3000
A = np.random.rand(N, N)

# Non-optimized (column-major access)
start = time.time()
total = 0
for j in range(N):
    for i in range(N):
        total += A[i, j]
end = time.time()
print("Column-major time:", end - start)

# Optimized (row-major access)
start = time.time()
total = 0
for i in range(N):
    for j in range(N):
        total += A[i, j]
end = time.time()
print("Row-major time:", end - start)
