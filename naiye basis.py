from sklearn.naive_bayes import GaussianNB
import pandas as pd

data = {
    "Income":[50,60,70,80],
    "CreditScore":[600,650,700,750],
    "LoanApproved":[0,0,1,1]
}

df = pd.DataFrame(data)
X = df[["Income","CreditScore"]]
y = df["LoanApproved"]

model = GaussianNB()
model.fit(X,y)

print("Prediction:", model.predict([[75,720]]))