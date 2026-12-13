import numpy as np
M = np.array([[1, 2, 3],
              [4, 5, 6]])
M.shape
M * 10
M.sum(axis=1)
M.sum(axis=1, keepdims=True)
print(M / M.sum(axis=1, keepdims=True))
