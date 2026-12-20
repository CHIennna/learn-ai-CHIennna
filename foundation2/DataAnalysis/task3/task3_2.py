import numpy as np

# 1
points_A = np.random.randint(0, 101, (5, 2))
points_B = np.random.randint(0, 101, (8, 2))

# 2
A = points_A.reshape(5,1,2)
B = points_B.reshape(1,8,2)
diff = A-B# 广播让diff的shape为 5，8，2，ijk表示a下标b下标xy下标
square = diff**2
distance_matrix = np.sqrt(np.sum(square, axis=2))

# 3
min_distance = np.min(distance_matrix, axis=1)

# 4
mask = distance_matrix<20
valid = np.any(mask, axis=0)
indices = np.where(valid)[0]