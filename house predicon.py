from sklearn.linear_model import LinearRegression
import pandas as pd

data = {
    "Area": [1000,1500,2000,2500],
    "Bedrooms": [2,3,3,4],
    "Price": [20,30,40,50]
}

df = pd.DataFrame(data)
X = df[["Area","Bedrooms"]]
y = df["Price"]

model = LinearRegression()
model.fit(X,y)

print("Predicted:", model.predict([[1800,3]]))