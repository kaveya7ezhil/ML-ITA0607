import numpy as np

arr = np.array([10,20,30,40,50])

filtered = arr[arr > 25]

print("Filtered:", filtered)
print("Mean:", np.mean(filtered))
print("Sum:", np.sum(filtered))