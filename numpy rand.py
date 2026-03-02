import numpy as np

data = np.random.randint(1,100,(10,3))

indices = np.random.permutation(len(data))
train_size = int(0.8*len(data))

train = data[indices[:train_size]]
test = data[indices[train_size:]]

print("Train:\n", train)
print("Test:\n", test)