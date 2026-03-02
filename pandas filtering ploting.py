import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Name":["A","B","C","D"],
    "Score":[75,88,92,60]
})

# Filtering
filtered = df[df["Score"] > 70]
print(filtered)

# Sorting
sorted_df = df.sort_values(by="Score", ascending=False)
print(sorted_df)

# Plotting
df.plot(x="Name", y="Score", kind="bar")
plt.title("Student Scores")
plt.show()