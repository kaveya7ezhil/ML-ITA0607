import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("Sleep_health_and_lifestyle_dataset.csv")

# Separate data based on Gender
male = df[df["Gender"] == "Male"]#Select only male rows
female = df[df["Gender"] == "Female"]

plt.figure()# Prevents overlapping with previous graphs

# Male data (Blue)
plt.scatter(male["Stress Level"], 
            male["Sleep Duration"], 
            color="blue", 
            label="Male")

# Female data (Red)
plt.scatter(female["Stress Level"], 
            female["Sleep Duration"], 
            color="red", 
            label="Female")

plt.title("Sleep Duration vs Stress Level (By Gender)")
plt.xlabel("Stress Level")
plt.ylabel("Sleep Duration (hours)")
plt.legend()

plt.show()