import numpy as np

# 1
data_matrix = np.arange(100)
data_matrix = data_matrix.reshape(10, 10)#之前错误写法np.reshape(data_matrix,(10, 10))没接收返回值

# 2
center = data_matrix[3:7, 3:7]

# 3
data_matrix[data_matrix>75] = 0

# 4
data_matrix = data_matrix.astype(float)
data_matrix *= 0.8

# 5
max_value = np.max(data_matrix)
index = np.argmax(data_matrix)
row, col = np.unravel_index(index, data_matrix.shape)