import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# Load CSV dataset
df = pd.read_csv(r'C:\Users\HP\Documents\test ml\play_tennies.csv')

print("Dataset:\n")
print(df)

# Encode categorical data
le = LabelEncoder()

for column in df.columns:
    df[column] = le.fit_transform(df[column])

# Separate features and target
X = df.drop("Play", axis=1)
y = df["Play"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# ID3 → use entropy
model = DecisionTreeClassifier(criterion="entropy")
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)

# Accuracy
print("\nAccuracy:", accuracy_score(y_test, y_pred))

# Predict new sample
# Example: Sunny, Cool, High, Strong
# (Check encoding order carefully)
new_sample = [[2, 0, 0, 1]]
prediction = model.predict(new_sample)

print("\nPrediction for new sample:", prediction)

if prediction[0] == 1:
    print("Result: Play = Yes")
else:
    print("Result: Play = No")