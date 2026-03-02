import csv
import copy

with open("training.csv") as f:
    data = list(csv.reader(f))

data = data[1:]

num_attributes = len(data[0]) - 1

S = ['0'] * num_attributes
G = [['?'] * num_attributes]

def is_consistent(h, x):
    return all(h[i] == '?' or h[i] == x[i] for i in range(len(h)))

for row in data:
    x = row[:-1]
    label = row[-1]

    if label == "Yes": 
        for i in range(num_attributes):
            if S[i] == '0':
                S[i] = x[i]
            elif S[i] != x[i]:
                S[i] = '?'
        G = [g for g in G if is_consistent(g, x)]

    else:  
        new_G = []
        for g in G:
            if is_consistent(g, x):
                for i in range(num_attributes):
                    if g[i] == '?':
                        if S[i] != '?':
                            new_h = copy.deepcopy(g)
                            new_h[i] = S[i]
                            new_G.append(new_h)
            else:
                new_G.append(g)
        G = new_G

print("Specific Boundary (S):", S)
print("General Boundary (G):", G)