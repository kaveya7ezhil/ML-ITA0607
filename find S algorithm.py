import numpy as np

data = np.array([
    ['Sunny', 'Warm', 'Normal', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Sunny', 'Warm', 'High', 'Strong', 'Warm', 'Same', 'Yes'],
    ['Rainy', 'Cold', 'High', 'Strong', 'Warm', 'Change', 'No']
])

h = None

for example in data:
    if example[-1] == "Yes":   
        if h is None:
            h = example[:-1]
        else:
            for i in range(len(h)):
                if h[i] != example[i]:
                    h[i] = '?'

print("Most Specific Hypothesis:")
print(h)